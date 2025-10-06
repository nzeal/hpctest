"""
Generic mpirun/mpiexec launcher backend.
"""

from typing import List

from core.abstracts import LauncherInterface
from core.config import JobConfig, ResourceConfig


class MpiRunLauncher(LauncherInterface):
    """Generic MPI launcher (mpirun/mpiexec)."""
    
    def generate_launch_command(
        self,
        job_config: JobConfig,
        executable: List[str],
        resource_config: ResourceConfig
    ) -> List[str]:
        """Generate mpirun launch command."""
        # Determine launcher command
        launcher = self.options.get('launcher', 'mpirun')
        
        cmd = [launcher]
        
        # Process specification
        cmd.extend(["-np", str(job_config.num_procs)])
        
        # Processes per node
        if resource_config.procs_per_node:
            cmd.extend(["-npernode", str(resource_config.procs_per_node)])
        
        # Hostfile if provided
        hostfile = self.options.get('hostfile')
        if hostfile:
            cmd.extend(["-hostfile", hostfile])
        
        # Binding options
        bind_to = self.options.get('bind_to', 'core')
        cmd.extend(["-bind-to", bind_to])
        
        # Map by
        map_by = self.options.get('map_by', 'socket')
        cmd.extend(["-map-by", map_by])
        
        # Custom MPI options
        for key, value in self.options.items():
            if key not in ('launcher', 'hostfile', 'bind_to', 'map_by'):
                if value is True:
                    cmd.append(f"-{key}")
                elif value is not False:
                    cmd.extend([f"-{key}", str(value)])
        
        # Add executable and arguments
        cmd.extend(executable)
        
        return cmd
    
    def supports_gpu_binding(self) -> bool:
        """Basic mpirun does not support GPU binding."""
        return False
