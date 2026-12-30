"""Synthetic short-video metadata for public UI previews."""


def get_short_videos_preview() -> list[dict[str, str]]:
    return [
        {
            "title": "معرفی مرکز نوآوری نمونه",
            "duration": "۰۰:۴۵",
            "description": "ویدئوی ساختگی برای بررسی چیدمان کتابخانه ویدئو.",
        },
        {
            "title": "یک ایده تا نمونه اولیه",
            "duration": "۰۰:۳۲",
            "description": "محتوای نمایشی فاقد ویدئوی واقعی.",
        },
    ]
