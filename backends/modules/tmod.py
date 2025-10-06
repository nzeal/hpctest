"""
TCL-based Environment Modules 3.x backend.
"""

import subprocess
from typing import List, Optional

from core.abstracts import ModuleSystemInterface


class TModBackend(ModuleSystemInterface):
    """Environment Modules 3.x (TCL-based) backend."""
    
    def generate_load_commands(self, modules: List[str]) -> List[str]:
        """Generate module load commands."""
        return [f"module load {module}" for module in modules]
    
    def generate_unload_commands(self, modules: List[str]) -> List[str]:
        """Generate module unload commands."""
        return [f"module unload {module}" for module in modules]
    
    def list_available_modules(self, pattern: Optional[str] = None) -> List[str]:
        """List available modules."""
        try:
            cmd = ["module", "avail"]
            if pattern:
                cmd.append(pattern)
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                shell=False
            )
            
            # Parse output (module avail sends to stderr)
            lines = result.stderr.split('\n')
            modules = []
            for line in lines:
                line = line.strip()
                if line and not line.startswith('-') and not line.endswith(':'):
                    # Extract module names
                    parts = line.split()
                    modules.extend(parts)
            
            return modules
            
        except Exception:
            return []
    
    def is_module_available(self, module: str) -> bool:
        """Check if a module is available."""
        available = self.list_available_modules(module)
        return module in available
