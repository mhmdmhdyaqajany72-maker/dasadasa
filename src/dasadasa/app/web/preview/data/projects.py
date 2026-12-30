"""Synthetic project and milestone fixtures for UI development."""


def get_projects_preview() -> list[dict[str, object]]:
    return [
        {
            "title": "سامانه پایش انرژی نمونه",
            "summary": "پروژه نمایشی برای تست فهرست و جزئیات.",
            "status": "در حال انجام",
            "supporter_count": 4,
            "required_skills": ["الکترونیک", "Python", "تحلیل داده"],
            "steps": [
                {"title": "تحلیل نیازمندی", "status": "تأییدشده"},
                {"title": "نمونه اولیه", "status": "در انتظار بررسی"},
            ],
        }
    ]
