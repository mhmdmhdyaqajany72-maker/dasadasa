"""Jinja2 environment factory for server-rendered pages."""
from functools import lru_cache
from pathlib import Path

from fastapi.templating import Jinja2Templates
from jinja2 import Environment, FileSystemLoader, select_autoescape

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
TEMPLATES_DIRECTORY = PACKAGE_ROOT / "templates"


@lru_cache(maxsize=1)
def get_templates() -> Jinja2Templates:
    """Return the process-wide Jinja2 template environment.

    Autoescaping is enabled for HTML-like templates. Presentation routes must
    pass explicit view models and must not expose repositories to templates.
    """
    environment = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIRECTORY)),
        autoescape=select_autoescape(("html", "htm", "xml")),
    )
    return Jinja2Templates(env=environment)
