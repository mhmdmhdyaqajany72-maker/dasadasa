"""Synthetic dashboard data used only by local/test UI previews."""

from typing import TypedDict


class Metric(TypedDict):
    label: str
    value: str
    hint: str


class Activity(TypedDict):
    title: str
    description: str
    status: str
    timestamp: str


def get_dashboard_preview() -> dict[str, object]:
    """Return fake dashboard data; never use as operational product data."""
    metrics: list[Metric] = [
        {
            "label": "پروژه‌های فعال",
            "value": "۱۸",
            "hint": "۴ مورد نیازمند بررسی",
        },
        {
            "label": "درخواست‌های جدید",
            "value": "۱۲",
            "hint": "۳ مورد امروز",
        },
        {
            "label": "دوره‌های منتشرشده",
            "value": "۲۴",
            "hint": "۶ دوره در حال تکمیل",
        },
        {
            "label": "شرکت‌کنندگان آزمون",
            "value": "۸۶",
            "hint": "۹ پاسخ در انتظار ارزیابی",
        },
    ]
    activities: list[Activity] = [
        {
            "title": "درخواست مشارکت در پروژه",
            "description": "یک درخواست جدید برای پروژه نمونه ثبت شده است.",
            "status": "در انتظار بررسی",
            "timestamp": "امروز، ۱۰:۲۰",
        },
        {
            "title": "ارسال گام پروژه",
            "description": "مستندات گام دوم پروژه نمونه ارسال شده است.",
            "status": "نیازمند بازبینی",
            "timestamp": "امروز، ۰۹:۴۵",
        },
        {
            "title": "ارسال پاسخ آزمون",
            "description": "یک پاسخ تشریحی برای ارزیابی ثبت شده است.",
            "status": "در انتظار ارزیابی",
            "timestamp": "دیروز، ۱۶:۱۰",
        },
    ]
    actions = [
        {"label": "تعریف پروژه", "url": "#project-create"},
        {"label": "ایجاد دوره", "url": "#course-create"},
        {"label": "ساخت آزمون", "url": "#assessment-create"},
        {"label": "بررسی درخواست‌ها", "url": "#requests"},
    ]
    return {"metrics": metrics, "activities": activities, "actions": actions}
