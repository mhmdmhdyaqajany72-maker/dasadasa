from fastapi import FastAPI

from dasadasa.app.web.static import mount_static_files


def test_static_files_are_mounted_once() -> None:
    app = FastAPI()

    mount_static_files(app)
    mount_static_files(app)

    static_routes = [route for route in app.routes if getattr(route, "name", None) == "static"]
    assert len(static_routes) == 1
