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


def test_design_system_showcase_renders_core_components() -> None:
    client = TestClient(app)

    response = client.get("/_preview/design-system")

    assert response.status_code == 200
    assert "کتابخانه طراحی داسا" in response.text
    assert "دکمه‌ها و عملیات" in response.text
    assert "ورودی‌ها و فرم‌ها" in response.text
    assert "نمایش Toast موفقیت" in response.text
    assert "باز کردن Modal" in response.text
    assert "داده نمایشی" in response.text or "محیط نمایشی" in response.text


def test_preview_routes_are_not_exposed_in_openapi() -> None:
    client = TestClient(app)

    schema = client.get("/openapi.json").json()

    assert "/_preview/admin/dashboard" not in schema.get("paths", {})
    assert "/_preview/design-system" not in schema.get("paths", {})
