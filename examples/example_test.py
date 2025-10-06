"""
Example test definition for HPC-ScaleTest.

This demonstrates how to define a scaling test for a benchmark application.
"""

from pathlib import Path
from core.test_definition import Test


def create_test():
    """Create and configure a test definition."""
    
    # Create test instance
    test = Test(
        name="lammps_benchmark",
        command=["./lmp_mpi", "-in", "input.lammps"],
        input_file=Path("./input.lammps"),
        output_dir=Path("./scaling_results")
    )
    
    # Configure backend systems
    test.set_backend(
        scheduler="slurm",      # Use Slurm scheduler
        launcher="srun",        # Use srun for MPI launch
        module_system="lmod",   # Use Lmod for modules
        build_system="cmake"    # Use CMake for building
    )
    
    # Configure computational resources
    test.set_resources(
        max_nodes=64,
        procs_per_node=128,
        gpus_per_node=0,
        time_limit="02:00:00",
        partition="compute",
        account="myproject",
        qos="normal"
    )
    
    # Configure scaling test
    test.set_scaling(
        scaling_type="strong",          # Strong scaling test
        max_nodes=64,                   # Scale up to 64 nodes
        initial_procs=(2, 2, 2),        # Start with 2x2x2 decomposition
        initial_domain=(10.0, 10.0, 10.0),
        initial_cells=(256, 256, 256)
    )
    
    # Setup environment
    test.set_modules([
        "gcc/11.2.0",
        "openmpi/4.1.1",
        "cmake/3.22.0"
    ])
    
    test.set_env({
        "OMP_NUM_THREADS": "1",
        "OMP_PROC_BIND": "close",
        "OMP_PLACES": "cores"
    })
    
    # Add pre-execution commands
    test.add_pre_command("echo 'Starting benchmark...'")
    test.add_pre_command("ulimit -s unlimited")
    
    # Add post-execution commands
    test.add_post_command("echo 'Benchmark completed'")
    
    return test


# Create the test instance
test = create_test()


# Alternative: Weak scaling example
def create_weak_scaling_test():
    """Example of weak scaling test configuration."""
    
    test = Test(
        name="vasp_weak_scaling",
        command=["./vasp_std"],
        output_dir=Path("./weak_scaling_results")
    )
    
    test.set_backend(
        scheduler="slurm",
        launcher="srun"
    )
    
    test.set_resources(
        max_nodes=128,
        procs_per_node=128,
        time_limit="04:00:00",
        partition="standard"
    )
    
    # Weak scaling: problem size grows with node count
    test.set_scaling(
        scaling_type="weak",
        max_nodes=128,
        initial_procs=(4, 4, 4),
        initial_domain=(20.0, 20.0, 20.0),
        initial_cells=(512, 512, 512)
    )
    
    test.set_modules(["intel/2022.0", "impi/2021.5"])
    
    return test


# Alternative: GPU test example
def create_gpu_test():
    """Example of GPU-accelerated test configuration."""
    
    test = Test(
        name="gromacs_gpu",
        command=["gmx_mpi", "mdrun", "-s", "topol.tpr"],
        input_file=Path("./topol.tpr")
    )
    
    test.set_backend(
        scheduler="slurm",
        launcher="srun"
    )
    
    test.set_resources(
        max_nodes=16,
        procs_per_node=4,    # 4 MPI ranks per node
        gpus_per_node=4,      # 4 GPUs per node
        time_limit="01:00:00",
        partition="gpu"
    )
    
    test.set_scaling(
        scaling_type="strong",
        max_nodes=16,
        initial_procs=(2, 2, 1)
    )
    
    test.set_modules([
        "gcc/11.2.0",
        "cuda/11.8",
        "openmpi/4.1.1",
        "gromacs/2023.1-gpu"
    ])
    
    test.set_env({
        "GMX_GPU_DD_COMMS": "true",
        "GMX_GPU_PME_PP_COMMS": "true"
    })
    
    return test
