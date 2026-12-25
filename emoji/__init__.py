"""Registry of drawings. Keys are code point sequences without U+FE0F."""
REGISTRY = {}


def key(text):
    return "-".join(f"{ord(ch):x}" for ch in text if ch != "\ufe0f")


def emoji(text):
    def deco(fn):
        k = key(text)
        assert k not in REGISTRY, f"{text} is drawn twice"
        REGISTRY[k] = fn
        return fn
    return deco


from . import faces, hands, objects, people  # noqa: E402,F401
