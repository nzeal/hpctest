"""
Test execution engine that orchestrates job submission and monitoring.
"""

import logging
import json
import time
from pathlib import Path
from datetime import datetime
from typing import List, Dict

from core.test_definition import Test
from core.config import JobConfig
from core.factory import BackendFactory
from core.types import JobStatus
from engine.scaling import ScalingEngine
from utils.file_utils import create_directory, copy_file


logger = logging.getLogger(__name__)


class TestRunner:
    """Orchestrates test execution across all scaling points."""
    
    def __init__(self, test: Test):
        self.test = test
        test.validate()
        
        # Create backend instances
        self.scheduler = BackendFactory.create_scheduler(
            test.backend_config.scheduler,
            test.backend_config.scheduler_options
        )
        self.launcher = BackendFactory.create_launcher(
            test.backend_config.launcher,
            test.backend_config.launcher_options
        )
        self.module_system = BackendFactory.create_module_system(
            test.backend_config.module_system,
            test.backend_config.module_options
        )
        
        # Create scaling engine
        self.scaling_engine = ScalingEngine(
            test.scaling_config,
            test.resource_config
        )
        
        # Setup output directory
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        scaling_type = test.scaling_config.scaling_type.value
        self.run_dir = test.output_dir / f"{test.name}_{scaling_type}_{timestamp}"
        create_directory(self.run_dir)
        
        logger.info(f"Test output directory: {self.run_dir}")
    
    def run(self) -> bool:
        """Execute the complete test suite."""
        logger.info(f"Starting test: {self.test.name}")
        logger.info(f"Scaling type: {self.test.scaling_config.scaling_type.value}")
        
        # Generate job configurations
        job_configs = self.scaling_engine.generate_job_configs()
        logger.info(f"Generated {len(job_configs)} job configurations")
        
        # Submit all jobs
        job_ids = {}
        for job_config in job_configs:
            job_id = self._submit_job(job_config)
            if job_id:
                job_ids[job_config.job_id] = job_id
                logger.info(f"Submitted {job_config.job_id}: {job_id}")
            else:
                logger.error(f"Failed to submit {job_config.job_id}")
                return False
        
        # Monitor job completion
        logger.info("Monitoring job completion...")
        results = self._monitor_jobs(job_ids)
        
        # Generate summary
        self._generate_summary(job_configs, results)
        
        # Check for failures
        failures = [k for k, v in results.items() if v != JobStatus.COMPLETED]
        if failures:
            logger.warning(f"Some jobs failed: {failures}")
            return False
        
        logger.info("All jobs completed successfully")
        return True
    
    def _submit_job(self, job_config: JobConfig) -> str:
        """Submit a single job."""
        # Create job directory
        job_dir = self.run_dir / job_config.job_id
        create_directory(job_dir)
        job_config.working_dir = job_dir
        
        # Copy input file if provided
        if self.test.input_file:
            copy_file(self.test.input_file, job_dir / self.test.input_file.name)
        
        # Generate environment setup
        env_setup = self._generate_env_setup()
        
        # Generate launch command
        launch_cmd = self.launcher.generate_launch_command(
            job_config,
            self.test.command,
            self.test.resource_config
        )
        
        # Generate job script
        script_content = self.scheduler.generate_job_script(
            job_config,
            self.test.resource_config,
            launch_cmd,
            env_setup
        )
        
        # Write job script
        script_path = job_dir / "job.sh"
        script_path.write_text(script_content)
        script_path.chmod(0o755)
        
        # Submit job
        try:
            job_id = self.scheduler.submit_job(script_path)
            
            # Save job metadata
            metadata = {
                'job_id': job_id,
                'num_nodes': job_config.num_nodes,
                'num_procs': job_config.num_procs,
                'procs_decomposition': job_config.procs_decomposition,
                'submitted_at': datetime.now().isoformat()
            }
            
            with open(job_dir / "metadata.json", 'w') as f:
                json.dump(metadata, f, indent=2)
            
            return job_id
            
        except Exception as e:
            logger.error(f"Failed to submit job: {e}")
            return None
    
    def _generate_env_setup(self) -> List[str]:
        """Generate environment setup commands."""
        commands = []
        
        # Load modules
        if self.test.environment_config.modules:
            commands.extend(
                self.module_system.generate_load_commands(
                    self.test.environment_config.modules
                )
            )
        
        # Set environment variables
        for key, value in self.test.environment_config.env_vars.items():
            commands.append(f"export {key}={value}")
        
        # Add pre-commands
        commands.extend(self.test.environment_config.pre_commands)
        
        return commands
    
    def _monitor_jobs(self, job_ids: Dict[str, str]) -> Dict[str, JobStatus]:
        """Monitor all jobs until completion."""
        results = {}
        pending = set(job_ids.keys())
        
        while pending:
            for job_name in list(pending):
                job_id = job_ids[job_name]
                status = self.scheduler.get_job_status(job_id)
                
                if status in (JobStatus.COMPLETED, JobStatus.FAILED, 
                             JobStatus.CANCELLED, JobStatus.TIMEOUT):
                    results[job_name] = status
                    pending.remove(job_name)
                    logger.info(f"{job_name}: {status.value}")
            
            if pending:
                time.sleep(10)  # Poll every 10 seconds
        
        return results
    
    def _generate_summary(
        self,
        job_configs: List[JobConfig],
        results: Dict[str, JobStatus]
    ):
        """Generate summary of test results."""
        summary = {
            'test_name': self.test.name,
            'scaling_type': self.test.scaling_config.scaling_type.value,
            'completed_at': datetime.now().isoformat(),
            'jobs': []
        }
        
        for config in job_configs:
            job_info = {
                'job_id': config.job_id,
                'num_nodes': config.num_nodes,
                'num_procs': config.num_procs,
                'status': results.get(config.job_id, JobStatus.UNKNOWN).value
            }
            summary['jobs'].append(job_info)
        
        summary_path = self.run_dir / "summary.json"
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)
        
        logger.info(f"Summary written to {summary_path}")
