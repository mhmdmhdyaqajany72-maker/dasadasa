# Web Preview

این بسته صفحات نمایشی و Fixtureهای فرانت‌اند را برای توسعه محلی فراهم می‌کند.

## محدودیت محیط
Router فقط در `APP_ENV=local` یا `APP_ENV=test` به برنامه متصل می‌شود. مسیر Preview در OpenAPI نمایش داده نمی‌شود و نباید در Production قابل دسترس باشد.

## ساختار
- router.py: Routeهای صرفاً نمایشی.
- data/: داده ساختگی و deterministic.
- view_models/: در صورت نیاز، مدل نمایش اختصاصی Preview.
- صفحات در `templates/preview/` قرار می‌گیرند.

## قواعد
عدم اتصال به DB، Redis یا API خارجی؛ عدم استفاده از داده واقعی کاربران؛ عدم پیاده‌سازی اعتبارسنجی/منطق تجاری؛ عدم استفاده از Preview به‌عنوان مسیر عملیات مدیریتی. جایگزینی Fixture با Application Query باید بدون تغییر غیرضروری Template انجام شود.
