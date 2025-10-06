"""
Slurm srun launcher backend with GPU binding support.
"""

from typing import List

from core.abstracts import LauncherInterface
from core.config import JobConfig, ResourceConfig


class SrunLauncher(LauncherInterface):
    """Slurm srun MPI launcher."""
    
    def generate_launch_command(
        self,
        job_config: JobConfig,
        executable: List[str],
        resource_config: ResourceConfig
    ) -> List[str]:
        """Generate srun launch command."""
        cmd = ["srun"]
        
        # Resource specification
        cmd.extend(["-N", str(job_config.num_nodes)])
        cmd.extend(["-n", str(job_config.num_procs)])
        cmd.extend(["--ntasks-per-node", str(resource_config.procs_per_node)])
        
        # GPU binding if GPUs are requested
        if resource_config.gpus_per_node > 0:
            cmd.extend(["--gpus-per-node", str(resource_config.gpus_per_node)])
            cmd.append("--gpu-bind=closest")
        
        # CPU binding for better performance
        cmd.append("--cpu-bind=cores")
        
        # Add custom options
        for key, value in self.options.items():
            if value is True:
                cmd.append(f"--{key}")
            elif value is not False:
                cmd.extend([f"--{key}", str(value)])
        
        # Add executable and arguments
        cmd.extend(executable)
        
        return cmd
    
    def supports_gpu_binding(self) -> bool:
        """srun supports GPU binding."""
        return True
