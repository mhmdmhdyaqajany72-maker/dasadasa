# Dasa Design System

## هدف
Design System داسا زبان بصری و کتابخانه کامپوننت مشترک برای وب‌سایت عمومی، فضای کاربری، پنل مدیریت و محیط‌های متمرکز آزمون/مسابقه است. این کتابخانه باید با فارسی و RTL، معماری FastAPI/Jinja2، CSS بومی و JavaScript ES Modules سازگار باشد.

## دامنه این مرحله
این نسخه Foundation و هسته کامپوننت‌ها را تحویل می‌دهد:
- Design Tokens، Typography، رنگ‌های برند و Semantic، فاصله، Radius، Border، Shadow، Z-index و Motion.
- Light/Dark Theme و قواعد RTL.
- Button و Icon Button و Link Button.
- Text/Email/Password/Number/Search/Date/Time/DateTime/Month/Week Input، Textarea، Select و Multi-select بومی.
- Checkbox، Checkbox Group، Radio Group، Toggle Switch، Input Group، Search Field، File Field، Form Field و Error Summary.
- Badge، Status Badge، Card، Avatar، Progress و Divider.
- Alert، Toast، Spinner، Skeleton و Empty State.
- Modal، Dropdown، Tabs، Tooltip، Popover و Accordion.
- Sidebar، Topbar، Breadcrumb، Context Panel و Drawer/Offcanvas رفتار واکنش‌گرا.
- Data Table پایه و Pagination نمایشی.
- نمونه Showcase و تست‌های قرارداد.

## خارج از دامنه این نسخه
Data Grid سمت سرور، Advanced/Combobox Select، Drag & Drop Uploader کامل، Date Picker تقویم شمسی، Rich Text Editor، Chart، Kanban، Tree View، Command Palette، Form Builder و ویجت‌های دامنه Projects/Education/Assessments/Competitions در فازهای بعدی طراحی می‌شوند. در این نسخه از Select بومی و ورودی Date/Time مرورگر استفاده می‌شود.

## معماری
- Template API: Jinja2 Macros در `src/dasadasa/templates/shared/macros/`.
- Template Wrappers: `src/dasadasa/templates/shared/components/`.
- CSS Tokens/Themes: `src/dasadasa/static/css/tokens/` و `themes/`.
- CSS Components: `src/dasadasa/static/css/components/`.
- JS Behaviours: `src/dasadasa/static/js/components/` و `core/`.
- Entrypoints: `src/dasadasa/static/{css,js}/entrypoints/`.
- Preview: `/_preview/design-system` فقط در local/test.
- Tests: `tests/ui/`.

## قرارداد اصلی
هر کامپوننت باید:
1. هدف و مالکیت مشخص داشته باشد.
2. API ورودی پایدار و کوچک داشته باشد.
3. Variant، Size و Stateهای لازم را تعریف کند.
4. در Light/Dark و RTL کار کند.
5. با Keyboard و Screen Reader قابل استفاده باشد.
6. هیچ مجوز یا قاعده تجاری را در Browser enforce نکند.
7. داده را با Jinja Autoescape و بدون HTML خام کاربر نمایش دهد.
8. تست Template/Asset یا تست تعاملی داشته باشد.

## اجرای Showcase
در محیط local یا test:
`/_preview/design-system`

این صفحه از ماکروهای واقعی استفاده می‌کند و داده ساختگی دارد. هیچ داده عملیاتی یا عملیات تغییردهنده‌ای ارائه نمی‌کند.

## مستندات
- [Foundation](foundations.md)
- [فهرست کامپوننت‌ها](component-inventory.md)
- [قراردادهای API و حالت‌ها](component-contracts.md)
- [راهنمای پیاده‌سازی](implementation-guidelines.md)
- [دسترس‌پذیری و RTL](accessibility-and-rtl.md)
