#!/bin/bash
# Complete file creation script for HPC-ScaleTest
# Run this in your hpc-scaletest directory

set -e

echo "================================"
echo "HPC-ScaleTest Setup"
echo "================================"
echo ""

# Create directory structure
echo "Creating directory structure..."
mkdir -p core
mkdir -p backends/schedulers backends/launchers backends/modules backends/builds
mkdir -p engine
mkdir -p utils
mkdir -p tests
mkdir -p examples

echo "✓ Directories created"
echo ""

# Create __init__.py files with proper imports
echo "Creating __init__.py files..."

cat > core/__init__.py << 'EOFPYTHON'
from .types import ScalingType, SchedulerBackend, LauncherBackend, ModuleBackend, BuildBackend, JobStatus
from .test_definition import Test
from .factory import BackendFactory
EOFPYTHON

cat > backends/__init__.py << 'EOFPYTHON'
__all__ = []
EOFPYTHON

cat > backends/schedulers/__init__.py << 'EOFPYTHON'
from .local import LocalScheduler
from .slurm import SlurmScheduler
__all__ = ['LocalScheduler', 'SlurmScheduler']
EOFPYTHON

cat > backends/launchers/__init__.py << 'EOFPYTHON'
from .srun import SrunLauncher
from .mpirun import MpiRunLauncher
__all__ = ['SrunLauncher', 'MpiRunLauncher']
EOFPYTHON

cat > backends/modules/__init__.py << 'EOFPYTHON'
from .nomod import NoModBackend
from .tmod import TModBackend
from .tmod4 import TMod4Backend
from .lmod import LModBackend
__all__ = ['NoModBackend', 'TModBackend', 'TMod4Backend', 'LModBackend']
EOFPYTHON

cat > backends/builds/__init__.py << 'EOFPYTHON'
from .make import MakeBackend
from .cmake import CMakeBackend
from .autotools import AutotoolsBackend
from .easybuild import EasyBuildBackend
from .spack import SpackBackend
__all__ = ['MakeBackend', 'CMakeBackend', 'AutotoolsBackend', 'EasyBuildBackend', 'SpackBackend']
EOFPYTHON

cat > engine/__init__.py << 'EOFPYTHON'
from .scaling import ScalingEngine
from .runner import TestRunner
__all__ = ['ScalingEngine', 'TestRunner']
EOFPYTHON

cat > utils/__init__.py << 'EOFPYTHON'
from .file_utils import create_directory, copy_file
from .logging_config import setup_logging
__all__ = ['create_directory', 'copy_file', 'setup_logging']
EOFPYTHON

touch tests/__init__.py
touch examples/__init__.py

echo "✓ __init__.py files created"
echo ""

# Verify structure
echo "Verifying structure..."
if [ -f "scaletest.py" ] && [ -d "core" ] && [ -d "backends" ]; then
    echo "✓ Basic structure verified"
else
    echo "✗ Missing files or directories"
    exit 1
fi

echo ""
echo "================================"
echo "Setup Complete!"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Copy the code for each module from the artifacts above"
echo "2. Make scaletest.py executable: chmod +x scaletest.py"
echo "3. Test: python scaletest.py list-backends"
echo ""
echo "Files you still need to create:"
echo "  - core/types.py"
echo "  - core/config.py"
echo "  - core/abstracts.py"
echo "  - core/factory.py"
echo "  - core/test_definition.py"
echo "  - All backend files (schedulers, launchers, modules, builds)"
echo "  - engine/scaling.py"
echo "  - engine/runner.py"
echo "  - utils/file_utils.py"
echo "  - utils/logging_config.py"
echo ""
echo "Refer to the artifacts above for the complete code of each file."
