"""Synthetic notification fixtures for UI development."""


def get_notifications_preview() -> list[dict[str, str]]:
    return [
        {
            "title": "درخواست شما بررسی شد",
            "message": "وضعیت درخواست نمونه به‌روزرسانی شد.",
            "read": "false",
        },
        {
            "title": "گام پروژه نیازمند بازبینی است",
            "message": "یک گام نمونه برای بررسی ارسال شده است.",
            "read": "true",
        },
    ]
