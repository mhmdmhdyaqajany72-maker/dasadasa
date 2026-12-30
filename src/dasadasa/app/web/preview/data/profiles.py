"""Synthetic profile fixtures for UI development."""


def get_profile_preview() -> dict[str, object]:
    return {
        "display_name": "کاربر نمونه",
        "headline": "مهندس نمونه و علاقه‌مند به توسعه محصول",
        "location": "تهران",
        "skills": ["Python", "طراحی محصول", "تحلیل داده"],
        "experiences": [
            {"title": "کارشناس توسعه", "organization": "سازمان نمونه", "period": "۱۴۰۲ تا اکنون"}
        ],
        "portfolio": [{"title": "پروژه نمونه", "description": "نمونه‌کار ساختگی برای نمایش رابط."}],
    }
