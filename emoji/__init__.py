"""Registry of drawings. Keys are code point sequences without U+FE0F."""
REGISTRY = {}


def key(text):
    return "-".join(f"{ord(ch):x}" for ch in text if ch != "\ufe0f")


def emoji(text):
    def deco(fn):
        k = key(text)
        if k in REGISTRY and REGISTRY[k].__module__ != fn.__module__:
            raise ValueError(f"{text} {k} is already drawn in {REGISTRY[k].__module__}")
        REGISTRY[k] = fn
        return fn
    return deco


def _load():
    import importlib, pkgutil, sys, traceback
    for m in sorted(x.name for x in pkgutil.iter_modules(__path__)):
        try:
            importlib.import_module(f"{__name__}.{m}")
        except Exception:
            print(f"emoji/{m}.py does not load:", file=sys.stderr)
            traceback.print_exc(limit=-2)


_load()
