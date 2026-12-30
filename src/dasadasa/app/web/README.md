# Web Presentation Integration

این بسته اتصال مشترک FastAPI، Jinja2 و منابع استاتیک را فراهم می‌کند؛ مالک منطق دامنه نیست.

## فایل‌ها
- templating.py: ساخت محیط Jinja2 و Autoescape.
- context.py: ساخت UI Context از داده‌های صریح Request و صفحه.
- static.py: Mount منابع عمومی زیر /static.
- preview/: Route و Fixture نمایشی فقط برای local/test.

## مرز مسئولیت
Routeهای واقعی HTML متعلق به Presentation ماژول‌های دامنه هستند. Route داده را از Application دریافت می‌کند، View Model می‌سازد و Template را فراخوانی می‌کند. app/web نباید به Repository دامنه متصل شود.

## UI Context
اطلاعات مشترک پوسته شامل surface، theme، title، breadcrumbs، sidebar groups، actions و context panel را نگهداری می‌کند. ساخت Context به معنی احراز هویت یا مجوزدهی نیست.

## Static
فقط فایل عمومی از مسیر Static ارائه می‌شود. فایل محرمانه، رزومه، پیوست پروژه و پاسخ آزمون باید از Files Module و پس از کنترل دسترسی تحویل شوند.

## تست
Jinja Autoescape، Compile قالب، مسیر Static، UI Context و عدم ثبت Preview در Production باید تست شوند.
