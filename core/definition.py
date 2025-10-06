"""
User-facing Test definition class.
"""

from pathlib import Path
from typing import List, Dict, Optional

from .config import (
    BackendConfig, ResourceConfig, ScalingConfig,
    EnvironmentConfig, BuildConfig
)
from .types import (
    ScalingType, SchedulerBackend, LauncherBackend,
    ModuleBackend, BuildBackend,
    ProcsDecomposition, DomainSize, CellCount,
    DEFAULT_OUTPUT_DIR
)


class Test:
    """
    User-facing test definition class.
    
    This provides a clean API for defining scaling tests without
    worrying about backend implementation details.
    """
    
    def __init__(
        self,
        name: str,
        command: List[str],
        input_file: Optional[Path] = None,
        output_dir: Optional[Path] = None
    ):
        """
        Initialize a test definition.
        
        Args:
            name: Test name (used for output directory naming)
            command: Command to execute (e.g., ["./my_app", "--input", "data.in"])
            input_file: Optional input file to copy to job directories
            output_dir: Base output directory
        """
        self.name = name
        self.command = command
        self.input_file = input_file
        self.output_dir = output_dir or Path(DEFAULT_OUTPUT_DIR)
        
        # Configuration objects
        self.backend_config = BackendConfig()
        self.resource_config = ResourceConfig()
        self.scaling_config = ScalingConfig()
        self.environment_config = EnvironmentConfig()
        self.build_config = BuildConfig()
    
    def set_backend(
        self,
        scheduler: str = "local",
        launcher: str = "srun",
        module_system: str = "nomod",
        build_system: Optional[str] = None
    ) -> 'Test':
        """Configure backend systems."""
        self.backend_config.scheduler = SchedulerBackend(scheduler)
        self.backend_config.launcher = LauncherBackend(launcher)
        self.backend_config.module_system = ModuleBackend(module_system)
        if build_system:
            self.backend_config.build_system = BuildBackend(build_system)
        return self
    
    def set_resources(
        self,
        max_nodes: int = 1,
        procs_per_node: int = 128,
        gpus_per_node: int = 0,
        memory_per_node: Optional[str] = None,
        time_limit: str = "01:00:00",
        partition: Optional[str] = None,
        account: Optional[str] = None,
        qos: Optional[str] = None,
        constraint: Optional[str] = None,
        reservation: Optional[str] = None
    ) -> 'Test':
        """Configure computational resources."""
        self.resource_config.max_nodes = max_nodes
        self.resource_config.procs_per_node = procs_per_node
        self.resource_config.gpus_per_node = gpus_per_node
        self.resource_config.memory_per_node = memory_per_node
        self.resource_config.time_limit = time_limit
        self.resource_config.partition = partition
        self.resource_config.account = account
        self.resource_config.qos = qos
        self.resource_config.constraint = constraint
        self.resource_config.reservation = reservation
        return self
    
    def set_scaling(
        self,
        scaling_type: str = "strong",
        max_nodes: int = 1,
        initial_procs: ProcsDecomposition = (1, 1, 1),
        initial_domain: Optional[DomainSize] = None,
        initial_cells: Optional[CellCount] = None,
        node_sequence: Optional[List[int]] = None
    ) -> 'Test':
        """Configure scaling test parameters."""
        self.scaling_config.scaling_type = ScalingType(scaling_type)
        self.scaling_config.max_nodes = max_nodes
        self.scaling_config.initial_procs = initial_procs
        self.scaling_config.initial_domain = initial_domain
        self.scaling_config.initial_cells = initial_cells
        self.scaling_config.node_sequence = node_sequence
        return self
    
    def set_modules(self, modules: List[str]) -> 'Test':
        """Set environment modules to load."""
        self.environment_config.modules = modules
        return self
    
    def set_env(self, env_vars: Dict[str, str]) -> 'Test':
        """Set environment variables."""
        self.environment_config.env_vars = env_vars
        return self
    
    def add_pre_command(self, command: str) -> 'Test':
        """Add a command to run before the main execution."""
        self.environment_config.pre_commands.append(command)
        return self
    
    def add_post_command(self, command: str) -> 'Test':
        """Add a command to run after the main execution."""
        self.environment_config.post_commands.append(command)
        return self
    
    def set_build(
        self,
        source_dir: Path,
        build_dir: Optional[Path] = None,
        install_dir: Optional[Path] = None,
        build_flags: Optional[Dict[str, str]] = None,
        parallel_jobs: int = 4
    ) -> 'Test':
        """Configure build settings."""
        self.build_config.source_dir = source_dir
        self.build_config.build_dir = build_dir
        self.build_config.install_dir = install_dir
        if build_flags:
            self.build_config.build_flags = build_flags
        self.build_config.parallel_jobs = parallel_jobs
        return self
    
    def validate(self) -> bool:
        """Validate the test configuration."""
        if not self.name:
            raise ValueError("Test name is required")
        if not self.command:
            raise ValueError("Test command is required")
        if self.scaling_config.max_nodes < 1:
            raise ValueError("max_nodes must be >= 1")
        if self.input_file and not self.input_file.exists():
            raise ValueError(f"Input file not found: {self.input_file}")
        return True
