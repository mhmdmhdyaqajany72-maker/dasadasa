"""Development-only routes for visual review of frontend templates."""
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from dasadasa.app.web.context import build_ui_context
from dasadasa.app.web.templating import get_templates
from .data.dashboard import get_dashboard_preview

router = APIRouter(prefix="/_preview", tags=["ui-preview"])


@router.get("/admin/dashboard", response_class=HTMLResponse, include_in_schema=False)
async def admin_dashboard(request: Request) -> HTMLResponse:
    """Render a dashboard with synthetic data; not an operational admin page."""
    ui = build_ui_context(
        request,
        surface="admin",
        page_title="خانه مدیریت",
        page_description="نمای کلی فعالیت‌های سامانه",
        active_nav="dashboard",
        breadcrumbs=[
            {"label": "مدیریت", "url": "#"},
            {"label": "خانه", "url": None},
        ],
        sidebar_groups=[
            {
                "label": "فضای کار",
                "items": [
                    {"label": "حساب کاربری", "url": "#account", "icon": "user"},
                    {
                        "label": "خانه",
                        "url": "/_preview/admin/dashboard",
                        "icon": "house",
                        "active": True,
                    },
                    {"label": "پروژه‌ها", "url": "#projects", "icon": "folder"},
                    {"label": "دوره‌ها", "url": "#courses", "icon": "book"},
                    {"label": "محتوا و رسانه", "url": "#content", "icon": "play"},
                    {
                        "label": "اعلان‌ها",
                        "url": "#notifications",
                        "icon": "bell",
                        "count": 3,
                    },
                    {
                        "label": "درخواست‌ها",
                        "url": "#requests",
                        "icon": "inbox",
                        "count": 3,
                    },
                ],
            },
            {
                "label": "مدیریت",
                "items": [
                    {"label": "کاربران", "url": "#users", "icon": "users"},
                    {"label": "سازمان‌ها", "url": "#organizations", "icon": "building"},
                    {
                        "label": "دوره‌های آموزشی",
                        "url": "#education",
                        "icon": "graduation-cap",
                    },
                    {
                        "label": "پروژه‌ها",
                        "url": "#project-admin",
                        "icon": "folder-kanban",
                    },
                    {
                        "label": "آزمون‌ها",
                        "url": "#assessments",
                        "icon": "clipboard-check",
                    },
                    {
                        "label": "مسابقه‌ها",
                        "url": "#competitions",
                        "icon": "trophy",
                    },
                    {
                        "label": "فرم‌های همکاری",
                        "url": "#collaboration",
                        "icon": "file-text",
                    },
                    {
                        "label": "حمایت‌ها",
                        "url": "#sponsorships",
                        "icon": "handshake",
                    },
                    {"label": "گزارش ممیزی", "url": "#audit", "icon": "history"},
                ],
            },
        ],
        context_panel={
            "visible": True,
            "title": "عملیات ویژه",
            "items": [
                {"label": "درخواست‌های بررسی‌نشده", "value": "۳"},
                {"label": "گام‌های منتظر تأیید", "value": "۴"},
                {"label": "ارزیابی‌های باز", "value": "۲"},
            ],
        },
    )
    context = {"request": request, **ui, "page": get_dashboard_preview()}
    return get_templates().TemplateResponse(
        request=request,
        name="preview/admin_dashboard.html",
        context=context,
    )
