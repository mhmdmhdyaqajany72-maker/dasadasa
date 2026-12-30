"""Synthetic collaboration form and request fixtures."""


def get_collaboration_preview() -> dict[str, list[dict[str, str]]]:
    return {
        "forms": [
            {"title": "درخواست همکاری در پروژه", "kind": "project_participation"},
            {"title": "پیشنهاد تعریف پروژه", "kind": "new_project"},
            {"title": "همکاری در بازاریابی و فروش", "kind": "sales"},
        ],
        "requests": [
            {"title": "درخواست مشارکت نمونه", "status": "در حال بررسی", "submitted_at": "امروز"},
        ],
    }
