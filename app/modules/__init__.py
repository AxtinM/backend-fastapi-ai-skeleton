import importlib
import pkgutil
from types import ModuleType

from app.core.router import APIRouter

PACKAGE_NAME = __name__
EAGER_FILES = ("models", "service", "services", "dependencies", "events")


def _iter_module_packages() -> list[str]:
    package = importlib.import_module(PACKAGE_NAME)
    package_path = package.__path__[0]

    module_bases: list[str] = []
    for _, module_name, is_package in pkgutil.iter_modules([package_path]):
        if is_package:
            module_bases.append(f"{PACKAGE_NAME}.{module_name}")

    return module_bases


def _import_optional(module_path: str) -> ModuleType | None:
    try:
        return importlib.import_module(module_path)
    except ModuleNotFoundError as exc:
        if exc.name == module_path:
            return None
        raise


def import_all_models() -> None:
    for module_base in _iter_module_packages():
        _import_optional(f"{module_base}.models")


def import_all_module_side_effects() -> None:
    for module_base in _iter_module_packages():
        for file_name in EAGER_FILES:
            _import_optional(f"{module_base}.{file_name}")


def include_all_routers(api_router: APIRouter) -> None:
    for module_base in _iter_module_packages():
        module = _import_optional(f"{module_base}.router")
        if module is not None and hasattr(module, "router"):
            api_router.include_router(module.router)


def build_api_router() -> APIRouter:
    api_router = APIRouter(prefix="/api")
    import_all_module_side_effects()
    include_all_routers(api_router)
    return api_router

