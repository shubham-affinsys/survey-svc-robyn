from .router import Router
from ...utils.forms import encryption_wrapper
import importlib
import pkgutil

# Import all modules in the package
package_name = __name__
for _, module_name, _ in pkgutil.iter_modules(__path__):
    importlib.import_module(f"{package_name}.{module_name}")


meta_callback_handler = encryption_wrapper(Router.handler)
