from fastapi import Request

from dasadasa.app.web.context import build_ui_context


def make_request(cookie: str = "") -> Request:
    headers = [(b"cookie", cookie.encode("latin-1"))] if cookie else []
    scope = {
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": "GET",
        "scheme": "http",
        "path": "/admin/projects/",
        "raw_path": b"/admin/projects/",
        "query_string": b"",
        "headers": headers,
        "server": ("testserver", 80),
        "client": ("testclient", 50000),
        "root_path": "",
    }
    return Request(scope)


def test_context_defaults_to_light_and_hides_optional_panel() -> None:
    result = build_ui_context(
        make_request(),
        surface="admin",
        page_title="مدیریت پروژه‌ها",
    )

    ui = result["ui"]
    assert ui["theme"] == "light"
    assert ui["context_panel"]["visible"] is False
    assert ui["surface"] == "admin"


def test_context_accepts_only_supported_dark_theme_value() -> None:
    dark_result = build_ui_context(
        make_request("dasa_theme=dark"),
        surface="workspace",
        page_title="فضای کاربری",
    )
    invalid_result = build_ui_context(
        make_request("dasa_theme=system"),
        surface="workspace",
        page_title="فضای کاربری",
    )

    assert dark_result["ui"]["theme"] == "dark"
    assert invalid_result["ui"]["theme"] == "light"
