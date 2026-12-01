import sys
import types
import importlib.abc
import importlib.machinery
from pathlib import Path

# The finder must not synthesize these. `ee.apps` is a real module. `ee.settings`
# and `ee.urls` stay absent. `ee.models.license` is the signal the MIT code uses
# to decide there is no license server.
_DENIED = frozenset({"ee.apps", "ee.settings", "ee.urls", "ee.models.license"})

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _denied(fullname: str) -> bool:
    return any(fullname == denied or fullname.startswith(denied + ".") for denied in _DENIED)


def _on_disk(fullname: str) -> bool:
    candidate = _REPO_ROOT.joinpath(*fullname.split("."))
    return candidate.with_suffix(".py").is_file() or (candidate / "__init__.py").is_file()


class _StubType(type):
    def __getattr__(cls, name: str) -> type:
        if name.startswith("_"):
            raise AttributeError(name)
        return _stub(f"{cls.__name__}.{name}")


def _stub(name: str) -> type:
    class_name = name.replace(".", "_")
    return _StubType(class_name, (_StubBase,), {"__module__": name, "_stub_name": name})


def stub_symbol(name: str) -> type:
    return _stub(name)


class _StubBase(metaclass=_StubType):
    def __init__(self, *args: object, **kwargs: object) -> None:
        raise RuntimeError(f"ee stub called: {type(self)._stub_name}")


class _StubModule(types.ModuleType):
    def __getattr__(self, name: str) -> type:
        if name.startswith("_"):
            raise AttributeError(name)
        return _stub(f"{self.__name__}.{name}")


class _Loader(importlib.abc.Loader):
    def create_module(self, spec: importlib.machinery.ModuleSpec) -> _StubModule:
        module = _StubModule(spec.name)
        module.__path__ = []
        module.__package__ = spec.name
        module.__file__ = f"<ee stub {spec.name}>"
        return module

    def exec_module(self, module: types.ModuleType) -> None:
        return None


class _Finder(importlib.abc.MetaPathFinder):
    def find_spec(
        self, fullname: str, path: object = None, target: object = None
    ) -> importlib.machinery.ModuleSpec | None:
        if fullname != "ee" and not fullname.startswith("ee."):
            return None
        if _denied(fullname) or _on_disk(fullname):
            return None
        return importlib.machinery.ModuleSpec(fullname, _Loader(), is_package=True)


def install() -> None:
    if any(isinstance(finder, _Finder) for finder in sys.meta_path):
        return
    sys.meta_path.insert(0, _Finder())
