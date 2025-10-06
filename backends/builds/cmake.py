"""
CMake build system backend.
"""

import subprocess
import logging
from pathlib import Path
from typing import Optional, Dict

from core.abstracts import BuildSystemInterface


logger = logging.getLogger(__name__)


class CMakeBackend(BuildSystemInterface):
    """CMake build system."""
    
    def configure(
        self,
        source_dir: Path,
        build_dir: Path,
        flags: Optional[Dict[str, str]] = None
    ) -> bool:
        """Configure with CMake."""
        try:
            build_dir.mkdir(parents=True, exist_ok=True)
            
            cmd = ["cmake", str(source_dir)]
            
            # Add CMake flags
            if flags:
                for key, value in flags.items():
                    cmd.append(f"-D{key}={value}")
            
            logger.info(f"Configuring with CMake: {' '.join(cmd)}")
            
            result = subprocess.run(
                cmd,
                cwd=build_dir,
                capture_output=True,
                text=True,
                check=True
            )
            
            logger.debug(result.stdout)
            logger.info("Configuration completed successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Configuration failed: {e.stderr}")
            return False
    
    def build(
        self,
        build_dir: Path,
        parallel_jobs: int = 1
    ) -> bool:
        """Build with CMake."""
        try:
            cmd = ["cmake", "--build", ".", "--parallel", str(parallel_jobs)]
            
            logger.info(f"Building with CMake: {' '.join(cmd)}")
            
            result = subprocess.run(
                cmd,
                cwd=build_dir,
                capture_output=True,
                text=True,
                check=True
            )
            
            logger.debug(result.stdout)
            logger.info("Build completed successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Build failed: {e.stderr}")
            return False
    
    def install(
        self,
        build_dir: Path,
        install_dir: Path
    ) -> bool:
        """Install with CMake."""
        try:
            cmd = ["cmake", "--install", ".", "--prefix", str(install_dir)]
            
            logger.info(f"Installing with CMake: {' '.join(cmd)}")
            
            result = subprocess.run(
                cmd,
                cwd=build_dir,
                capture_output=True,
                text=True,
                check=True
            )
            
            logger.debug(result.stdout)
            logger.info("Installation completed successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Installation failed: {e.stderr}")
            return False
    
    def clean(self, build_dir: Path) -> bool:
        """Clean CMake build."""
        try:
            subprocess.run(
                ["cmake", "--build", ".", "--target", "clean"],
                cwd=build_dir,
                capture_output=True,
                check=True
            )
            logger.info("Clean completed successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Clean failed: {e.stderr}")
            return False
