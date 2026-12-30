"""Synthetic course and lesson fixtures for UI development."""


def get_courses_preview() -> list[dict[str, object]]:
    return [
        {
            "title": "مبانی توسعه محصول",
            "description": "دوره نمونه برای نمایش کاتالوگ و محیط یادگیری.",
            "parts": [
                {"title": "قسمت اول: مسئله", "position": 1, "free": True},
                {"title": "قسمت دوم: کاربر", "position": 2, "free": True},
                {"title": "قسمت سوم: راه‌حل", "position": 3, "free": True},
                {"title": "قسمت چهارم: اعتبارسنجی", "position": 4, "free": False},
            ],
        }
    ]
