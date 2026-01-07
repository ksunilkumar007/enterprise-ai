import pkgutil
import importlib
from .registry import ToolRegistry

# Automatically import all modules in the current directory
for loader, module_name, is_pkg in pkgutil.walk_packages(__path__):
    if module_name != 'registry':  # Don't import the registry itself
        importlib.import_module(f'.{module_name}', __package__)

# Expose the central registry for the Bridge and Agents
__all__ = ['ToolRegistry']