"""Catalog-backed text for new development capabilities; protocol IDs remain data."""
import json
from functools import lru_cache
from pathlib import Path

@lru_cache(maxsize=3)
def catalog(language='en'):
    root=Path(__file__).parent/'locales'
    base=json.loads((root/'en.json').read_text(encoding='utf-8'))
    if language in ('he','ru'):
        base.update(json.loads((root/(language+'.json')).read_text(encoding='utf-8')))
    # Small feature catalogs use the same translation lookup and fallback.
    first_use=json.loads((root/"ssh_first_use.json").read_text(encoding="utf-8"))
    base.update(first_use["en"])
    base.update(first_use.get(language, {}))
    return base

def t(key,language='en',**values):
    return catalog(language)[key].format(**values)

class CapabilityError(ValueError):
    def __init__(self,key,**values):
        self.code=key
        self.values=values
        super().__init__(t(key,**values))
