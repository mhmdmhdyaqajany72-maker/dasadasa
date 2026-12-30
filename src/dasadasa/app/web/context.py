"""Construction helpers for shared server-rendered UI context."""
from collections.abc import Mapping, Sequence
from typing import Literal

from fastapi import Request

Surface = Literal["public", "auth", "workspace", "admin", "focused"]
Theme = Literal["light", "dark"]


def build_ui_context(
    request: Request,
    *,
    surface: Surface,
    page_title: str,
    page_description: str = "",
    active_nav: str | None = None,
    breadcrumbs: Sequence[Mapping[str, str | None]] = (),
    sidebar_groups: Sequence[Mapping[str, object]] = (),
    public_navigation: Sequence[Mapping[str, object]] = (),
    page_actions: Sequence[Mapping[str, object]] = (),
    context_panel: Mapping[str, object] | None = None,
) -> dict[str, object]:
    """Build presentation-only context from already-authorized display data."""
    requested_theme = request.cookies.get("dasa_theme", "light")
    theme: Theme = "dark" if requested_theme == "dark" else "light"

    panel = dict(context_panel or {})
    panel.setdefault("visible", False)

    return {
        "ui": {
            "surface": surface,
            "theme": theme,
            "page_title": page_title,
            "page_description": page_description,
            "active_nav": active_nav,
            "request_path": request.url.path,
            "breadcrumbs": [dict(item) for item in breadcrumbs],
            "sidebar_groups": [dict(group) for group in sidebar_groups],
            "public_navigation": [dict(item) for item in public_navigation],
            "page_actions": [dict(item) for item in page_actions],
            "context_panel": panel,
        }
    }
