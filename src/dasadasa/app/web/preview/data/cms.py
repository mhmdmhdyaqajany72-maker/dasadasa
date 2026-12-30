"""Synthetic public content fixtures for UI development."""


def get_cms_preview() -> dict[str, list[dict[str, str]]]:
    return {
        "news": [
            {
                "title": "آغاز فراخوان همکاری",
                "date": "۱۴۰۵/۰۹/۲۰",
                "summary": "خبر نمونه برای آزمایش صفحه اخبار.",
            },
            {
                "title": "گزارش رویداد نوآوری",
                "date": "۱۴۰۵/۰۹/۱۵",
                "summary": "محتوای ساختگی و بدون اطلاعات واقعی.",
            },
        ],
        "events": [
            {"title": "نشست تخصصی نمونه", "date": "۱۴۰۶/۰۱/۲۰", "location": "مرکز نوآوری نمونه"},
        ],
    }
