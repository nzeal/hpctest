"""
Lua-based Lmod module system backend.
"""

import subprocess
import json
from typing import List, Optional

from core.abstracts import ModuleSystemInterface


class LModBackend(ModuleSystemInterface):
    """Lmod (Lua-based) module system backend."""
    
    def generate_load_commands(self, modules: List[str]) -> List[str]:
        """Generate module load commands."""
        return [f"module load {module}" for module in modules]
    
    def generate_unload_commands(self, modules: List[str]) -> List[str]:
        """Generate module unload commands."""
        return [f"module unload {module}" for module in modules]
    
    def list_available_modules(self, pattern: Optional[str] = None) -> List[str]:
        """List available modules using spider."""
        try:
            cmd = ["module", "-t", "avail"]
            if pattern:
                cmd.append(pattern)
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                shell=False
            )
            
            lines = result.stderr.split('\n')
            modules = []
            
            for line in lines:
                line = line.strip()
                if line and not line.startswith('-') and not line.endswith(':'):
                    # Remove (default) markers
                    line = line.replace('(default)', '').strip()
                    if line:
                        modules.append(line)
            
            return modules
            
        except Exception:
            return []
    
    def spider_search(self, pattern: str) -> List[str]:
        """Use Lmod spider to search for modules."""
        try:
            result = subprocess.run(
                ["module", "spider", pattern],
                capture_output=True,
                text=True
            )
            
            # Parse spider output
            modules = []
            for line in result.stdout.split('\n'):
                line = line.strip()
                if line and not line.startswith('-'):
                    modules.append(line)
            
            return modules
            
        except Exception:
            return []
    
    def is_module_available(self, module: str) -> bool:
        """Check if a module is available."""
        try:
            result = subprocess.run(
                ["module", "is-avail", module],
                capture_output=True
            )
            return result.returncode == 0
        except Exception:
            return False
