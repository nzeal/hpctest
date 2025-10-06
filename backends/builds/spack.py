"""
Spack package manager integration backend.
"""

import subprocess
import logging
from pathlib import Path
from typing import Optional, Dict

from core.abstracts import BuildSystemInterface


logger = logging.getLogger(__name__)


class SpackBackend(BuildSystemInterface):
    """Spack package manager integration."""
    
    def configure(
        self,
        source_dir: Path,
        build_dir: Path,
        flags: Optional[Dict[str, str]] = None
    ) -> bool:
        """Spack doesn't have separate configure."""
        logger.info("Spack handles configuration automatically")
        return True
    
    def build(
        self,
        build_dir: Path,
        parallel_jobs: int = 1
    ) -> bool:
        """Build with Spack."""
        try:
            package = self.options.get('package')
            if not package:
                logger.error("No Spack package specified")
                return False
            
            cmd = ["spack", "install", f"-j{parallel_jobs}"]
            
            # Add package spec
            cmd.append(package)
            
            # Add variants if specified
            variants = self.options.get('variants', {})
            for key, value in variants.items():
                if value is True:
                    cmd[-1] += f"+{key}"
                elif value is False:
                    cmd[-1] += f"~{key}"
                else:
                    cmd[-1] += f" {key}={value}"
            
            logger.info(f"Building with Spack: {' '.join(cmd)}")
            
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
        """Spack installs automatically during build."""
        logger.info("Spack handles installation during build")
        return True
    
    def clean(self, build_dir: Path) -> bool:
        """Clean Spack build cache."""
        try:
            package = self.options.get('package')
            if package:
                subprocess.run(
                    ["spack", "uninstall", "-y", package],
                    capture_output=True,
                    check=True
                )
            logger.info("Clean completed successfully")
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"Clean failed: {e.stderr}")
            return False
