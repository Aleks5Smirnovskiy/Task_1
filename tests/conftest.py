import importlib
import sys
import types


def pytest_configure():
    """Map flat modules to praktikum.* imports used in source files."""
    if "praktikum" in sys.modules:
        return

    package = types.ModuleType("praktikum")
    package.__path__ = []
    sys.modules["praktikum"] = package

    for module_name in ["bun", "ingredient", "ingredient_types", "burger", "database"]:
        module = importlib.import_module(module_name)
        setattr(package, module_name, module)
        sys.modules[f"praktikum.{module_name}"] = module