"""
No-op module system backend for systems without environment modules.
"""

from typing import List, Optional

from core.abstracts import ModuleSystemInterface


class NoModBackend(ModuleSystemInterface):
    """No-op backend when no module system is available."""
    
    def generate_load_commands(self, modules: List[str]) -> List[str]:
        """No commands needed."""
        return []
    
    def generate_unload_commands(self, modules: List[str]) -> List[str]:
        """No commands needed."""
        return []
    
    def list_available_modules(self, pattern: Optional[str] = None) -> List[str]:
        """No modules available."""
        return []
    
    def is_module_available(self, module: str) -> bool:
        """No modules available."""
        return False