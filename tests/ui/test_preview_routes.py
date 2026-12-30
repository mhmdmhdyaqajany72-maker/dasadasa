"""Tests for development-only UI preview routes."""
from fastapi.testclient import TestClient

from dasadasa.app.main import app


def test_admin_dashboard_preview_renders_synthetic_content() -> None:
    client = TestClient(app)

    response = client.get("/_preview/admin/dashboard")

    assert response.status_code == 200
    assert "خانه مدیریت" in response.text
    assert "داده آزمایشی" in response.text
    assert "پروژه‌های فعال" in response.text


def test_preview_route_is_not_exposed_in_openapi() -> None:
    client = TestClient(app)

    schema = client.get("/openapi.json").json()

    assert "/_preview/admin/dashboard" not in schema.get("paths", {})
