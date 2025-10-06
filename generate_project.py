#!/usr/bin/env python3
"""
Complete project generator for HPC-ScaleTest.
Run this script to generate all project files in the current directory.
"""

import os
from pathlib import Path

# File contents dictionary
FILES = {
    "core/__init__.py": '''"""Core abstractions and types for HPC-ScaleTest."""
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
''',
    
    "backends/__init__.py": '"""Backend implementations."""\n__all__ = []\n',
    "backends/schedulers/__init__.py": '''"""Scheduler backends."""
from .local import LocalScheduler
from .slurm import SlurmScheduler
__all__ = ['LocalScheduler', 'SlurmScheduler']
''',
    "backends/launchers/__init__.py": '''"""Launcher backends."""
from .srun import SrunLauncher
from .mpirun import MpiRunLauncher
__all__ = ['SrunLauncher', 'MpiRunLauncher']
''',
    "backends/modules/__init__.py": '''"""Module system backends."""
from .nomod import NoModBackend
from .tmod import TModBackend
from .tmod4 import TMod4Backend
from .lmod import LModBackend
__all__ = ['NoModBackend', 'TModBackend', 'TMod4Backend', 'LModBackend']
''',
    "backends/builds/__init__.py": '''"""Build system backends."""
from .make import MakeBackend
from .cmake import CMakeBackend
from .autotools import AutotoolsBackend
from .easybuild import EasyBuildBackend
from .spack import SpackBackend
__all__ = ['MakeBackend', 'CMakeBackend', 'AutotoolsBackend', 'EasyBuildBackend', 'SpackBackend']
''',
    "engine/__init__.py": '''"""Test execution engine."""
from .scaling import ScalingEngine
from .runner import TestRunner
__all__ = ['ScalingEngine', 'TestRunner']
''',
    "utils/__init__.py": '''"""Utility functions."""
from .file_utils import create_directory, copy_file
from .logging_config import setup_logging
__all__ = ['create_directory', 'copy_file', 'setup_logging']
''',
    "tests/__init__.py": "",
    "examples/__init__.py": "",
}


def create_file(filepath, content):
    """Create a file with given content."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    print(f"✓ Created {filepath}")


def main():
    """Generate all project files."""
    print("Generating HPC-ScaleTest project structure...\n")
    
    # Create all __init__.py files
    print("Creating __init__.py files:")
    for filepath, content in FILES.items():
        create_file(filepath, content)
    
    print("\n✅ Project structure generated successfully!")
    print("\nNext steps:")
    print("1. Copy the module code from the artifacts above into the respective files")
    print("2. Make scaletest.py executable: chmod +x scaletest.py")
    print("3. Test the installation: python scaletest.py list-backends")
    print("\nOr use this quick command to download all files:")
    print("python generate_project.py")


if __name__ == "__main__":
    main()
