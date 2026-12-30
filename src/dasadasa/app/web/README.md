# Web Presentation Integration

این بسته اتصال مشترک FastAPI به Jinja2 و منابع استاتیک را فراهم می‌کند. این بسته مالک منطق هیچ Bounded Context نیست.

## فایل‌ها
- templating.py: مسیر Templateها و ساخت Jinja2Templates با Autoescape.
- context.py: ساخت UI Context مشترک از Request و پارامترهای صریح صفحه.
- static.py: تعیین مسیر Static و Mount کردن StaticFiles.
- __init__.py: تعریف بسته.

## مرز مسئولیت
Routeهای HTML در modules/<module>/presentation/pages/ قرار می‌گیرند. Route داده را از Application دریافت می‌کند، View Model می‌سازد و Jinja را فراخوانی می‌کند. app/web نباید Use Caseهای تجاری را نگه دارد یا برای ساخت Context به Repositoryهای دامنه مراجعه کند.

## UI Context
UI Context شامل سطح محیط (surface)، تم، عنوان، Breadcrumb، آیتم Navigation و اطلاعات Context Panel است. داده‌های آن باید از منبع معتبر و با حداقل نیاز تأمین شوند. تابع Context به‌خودی‌خود هویت یا مجوز کاربر را تعیین نمی‌کند.

## Static
مسیر /static فقط فایل‌های عمومی بسته را ارائه می‌کند. فایل‌های محرمانه یا آپلود کاربر در این مسیر قرار نمی‌گیرند.

## تست
مسیر Template و Static باید در اجرای منبع و پس از ساخت wheel معتبر باشند. Jinja Autoescape و مسیر فایل‌ها باید تست شوند. در Production، Template caching و تنظیمات CSP/CSRF باید با تنظیمات عملیاتی هماهنگ شوند.
