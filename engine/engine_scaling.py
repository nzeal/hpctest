"""
Scaling configuration generator for strong and weak scaling tests.
"""

import logging
from typing import List, Tuple
from pathlib import Path

from core.config import ScalingConfig, JobConfig, ResourceConfig
from core.types import ScalingType, ProcsDecomposition, DomainSize, CellCount


logger = logging.getLogger(__name__)


class ScalingEngine:
    """Generate job configurations for scaling tests."""
    
    def __init__(
        self,
        scaling_config: ScalingConfig,
        resource_config: ResourceConfig
    ):
        self.scaling_config = scaling_config
        self.resource_config = resource_config
    
    def generate_job_configs(self) -> List[JobConfig]:
        """Generate job configurations for all scaling points."""
        node_sequence = self.scaling_config.get_node_sequence()
        
        if self.scaling_config.scaling_type == ScalingType.STRONG:
            return self._generate_strong_scaling(node_sequence)
        else:
            return self._generate_weak_scaling(node_sequence)
    
    def _generate_strong_scaling(self, node_sequence: List[int]) -> List[JobConfig]:
        """
        Generate strong scaling configurations.
        
        Problem size remains constant, increase parallelism.
        """
        configs = []
        px, py, pz = self.scaling_config.initial_procs
        
        for num_nodes in node_sequence:
            total_procs = num_nodes * self.resource_config.procs_per_node
            
            # Calculate new decomposition (alternate doubling x and y)
            current_procs = px * py * pz
            while current_procs < total_procs:
                if px <= py:
                    px *= 2
                else:
                    py *= 2
                current_procs = px * py * pz
            
            job_id = f"nodes_{num_nodes}"
            
            config = JobConfig(
                job_id=job_id,
                num_nodes=num_nodes,
                num_procs=total_procs,
                procs_decomposition=(px, py, pz),
                domain_size=self.scaling_config.initial_domain,
                cell_count=self.scaling_config.initial_cells
            )
            
            configs.append(config)
            logger.debug(
                f"Strong scaling: {num_nodes} nodes, "
                f"procs=({px}, {py}, {pz}), "
                f"total={total_procs}"
            )
        
        return configs
    
    def _generate_weak_scaling(self, node_sequence: List[int]) -> List[JobConfig]:
        """
        Generate weak scaling configurations.
        
        Problem size grows proportionally with parallelism.
        """
        configs = []
        px, py, pz = self.scaling_config.initial_procs
        
        initial_domain = self.scaling_config.initial_domain
        initial_cells = self.scaling_config.initial_cells
        
        for num_nodes in node_sequence:
            total_procs = num_nodes * self.resource_config.procs_per_node
            
            # Calculate scaling factor
            initial_total = self.scaling_config.initial_procs[0] * \
                           self.scaling_config.initial_procs[1] * \
                           self.scaling_config.initial_procs[2]
            scale_factor = total_procs / initial_total
            
            # Scale decomposition
            current_procs = px * py * pz
            while current_procs < total_procs:
                if px <= py:
                    px *= 2
                else:
                    py *= 2
                current_procs = px * py * pz
            
            # Scale domain and cells if provided
            scaled_domain = None
            scaled_cells = None
            
            if initial_domain:
                dx, dy, dz = initial_domain
                scaled_domain = (
                    dx * (px / self.scaling_config.initial_procs[0]),
                    dy * (py / self.scaling_config.initial_procs[1]),
                    dz * (pz / self.scaling_config.initial_procs[2])
                )
            
            if initial_cells:
                nx, ny, nz = initial_cells
                scaled_cells = (
                    int(nx * (px / self.scaling_config.initial_procs[0])),
                    int(ny * (py / self.scaling_config.initial_procs[1])),
                    int(nz * (pz / self.scaling_config.initial_procs[2]))
                )
            
            job_id = f"nodes_{num_nodes}"
            
            config = JobConfig(
                job_id=job_id,
                num_nodes=num_nodes,
                num_procs=total_procs,
                procs_decomposition=(px, py, pz),
                domain_size=scaled_domain,
                cell_count=scaled_cells
            )
            
            configs.append(config)
            logger.debug(
                f"Weak scaling: {num_nodes} nodes, "
                f"procs=({px}, {py}, {pz}), "
                f"domain={scaled_domain}, "
                f"cells={scaled_cells}"
            )
        
        return configs
        