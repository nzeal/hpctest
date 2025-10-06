#!/bin/bash
# Setup script for HPC-ScaleTest project structure

set -e

echo "Setting up HPC-ScaleTest project structure..."

# Create directory structure
mkdir -p core
mkdir -p backends/schedulers
mkdir -p backends/launchers
mkdir -p backends/modules
mkdir -p backends/builds
mkdir -p engine
mkdir -p utils
mkdir -p tests
mkdir -p examples

# Create __init__.py files
echo "Creating __init__.py files..."

# core/__init__.py
cat > core/__init__.py << 'EOF'
"""Core abstractions and types for HPC-ScaleTest."""
from .types import (
    ScalingType, SchedulerBackend, LauncherBackend,
    ModuleBackend, BuildBackend, JobStatus
)
from .test_definition import Test
from .factory import BackendFactory

__all__ = [
    'ScalingType', 'SchedulerBackend', 'LauncherBackend',
    'ModuleBackend', 'BuildBackend', 'JobStatus',
    'Test', 'BackendFactory'
]
EOF

# backends/__init__.py
cat > backends/__init__.py << 'EOF'
"""Backend implementations for HPC-ScaleTest."""
__all__ = []
EOF

# backends/schedulers/__init__.py
cat > backends/schedulers/__init__.py << 'EOF'
"""Scheduler backend implementations."""
from .local import LocalScheduler
from .slurm import SlurmScheduler
__all__ = ['LocalScheduler', 'SlurmScheduler']
EOF

# backends/launchers/__init__.py
cat > backends/launchers/__init__.py << 'EOF'
"""MPI launcher backend implementations."""
from .srun import SrunLauncher
from .mpirun import MpiRunLauncher
__all__ = ['SrunLauncher', 'MpiRunLauncher']
EOF

# backends/modules/__init__.py
cat > backends/modules/__init__.py << 'EOF'
"""Module system backend implementations."""
from .nomod import NoModBackend
from .tmod import TModBackend
from .tmod4 import TMod4Backend
from .lmod import LModBackend
__all__ = ['NoModBackend', 'TModBackend', 'TMod4Backend', 'LModBackend']
EOF

# backends/builds/__init__.py
cat > backends/builds/__init__.py << 'EOF'
"""Build system backend implementations."""
from .make import MakeBackend
from .cmake import CMakeBackend
from .autotools import AutotoolsBackend
from .easybuild import EasyBuildBackend
from .spack import SpackBackend
__all__ = ['MakeBackend', 'CMakeBackend', 'AutotoolsBackend', 'EasyBuildBackend', 'SpackBackend']
EOF

# engine/__init__.py
cat > engine/__init__.py << 'EOF'
"""Test execution engine for HPC-ScaleTest."""
from .scaling import ScalingEngine
from .runner import TestRunner
__all__ = ['ScalingEngine', 'TestRunner']
EOF

# utils/__init__.py
cat > utils/__init__.py << 'EOF'
"""Utility functions for HPC-ScaleTest."""
from .file_utils import create_directory, copy_file
from .logging_config import setup_logging
__all__ = ['create_directory', 'copy_file', 'setup_logging']
EOF

# tests/__init__.py
touch tests/__init__.py

# examples/__init__.py
touch examples/__init__.py

echo "✓ Directory structure created"
echo "✓ __init__.py files created"
echo ""
echo "Project structure is ready!"
echo "Next steps:"
echo "1. Copy the individual module files from the artifacts into their respective directories"
echo "2. Run: chmod +x scaletest.py"
echo "3. Test: python scaletest.py list-backends"
