"""
Standard Makefile-based build system backend.
"""

import subprocess
import logging
from pathlib import Path
from typing import Optional, Dict

from core.abstracts import BuildSystemInterface


logger = logging.getLogger(__name__)


class MakeBackend(BuildSystemInterface):
    """Standard Make build system."""
    
    def configure(
        self,
        source_dir: Path,
        build_dir: Path,
        flags: Optional[Dict[str, str]] = None
    ) -> bool:
        """Make doesn't have a separate configure step."""
        logger.info("Make build system doesn't require configuration")
        return True
    
    def build(
        self,
        build_dir: Path,
        parallel_jobs: int = 1
    ) -> bool:
        """Execute make build."""
        try:
            cmd = ["make", f"-j{parallel_jobs}"]
            
            logger.info(f"Building with make: {' '.join(cmd)}")
            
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
        """Execute make install."""
        try:
            cmd = ["make", "install", f"PREFIX={install_dir}"]
            
            logger.info(f"Installing with make: {' '.join(cmd)}")
            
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
        """Execute make clean."""
        try:
            subprocess.run(
                ["make", "clean"],
                cwd=build_dir,
                capture_output=True,
                check=True
            )
            logger.info("Clean completed successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Clean failed: {e.stderr}")
            return False
