"""Mount public package assets; private uploads must use the Files module."""
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
STATIC_DIRECTORY = PACKAGE_ROOT / "static"


def mount_static_files(app: FastAPI) -> None:
    """Mount public UI assets once under /static."""
    if any(getattr(route, "name", None) == "static" for route in app.routes):
        return

    app.mount(
        "/static",
        StaticFiles(directory=str(STATIC_DIRECTORY), check_dir=False),
        name="static",
    )
