"""
EasyBuild integration backend.
"""

import subprocess
import logging
from pathlib import Path
from typing import Optional, Dict

from core.abstracts import BuildSystemInterface


logger = logging.getLogger(__name__)


class EasyBuildBackend(BuildSystemInterface):
    """EasyBuild package manager integration."""
    
    def configure(
        self,
        source_dir: Path,
        build_dir: Path,
        flags: Optional[Dict[str, str]] = None
    ) -> bool:
        """EasyBuild doesn't have separate configure."""
        logger.info("EasyBuild handles configuration automatically")
        return True
    
    def build(
        self,
        build_dir: Path,
        parallel_jobs: int = 1
    ) -> bool:
        """Build with EasyBuild."""
        try:
            # Look for easyconfig file
            easyconfig = self.options.get('easyconfig')
            if not easyconfig:
                logger.error("No easyconfig file specified")
                return False
            
            cmd = [
                "eb",
                str(easyconfig),
                f"--parallel={parallel_jobs}",
                "--robot"
            ]
            
            # Add buildpath if specified
            if build_dir:
                cmd.append(f"--buildpath={build_dir}")
            
            logger.info(f"Building with EasyBuild: {' '.join(cmd)}")
            
            result = subprocess.run(
                cmd,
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
        """EasyBuild installs automatically during build."""
        logger.info("EasyBuild handles installation during build")
        return True
    
    def clean(self, build_dir: Path) -> bool:
        """Clean EasyBuild temporary files."""
        try:
            import shutil
            if build_dir.exists():
                shutil.rmtree(build_dir)
            logger.info("Clean completed successfully")
            return True
        except Exception as e:
            logger.error(f"Clean failed: {e}")
            return False
