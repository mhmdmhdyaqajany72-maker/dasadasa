# معماری رابط کاربری داسا

این پوشه مرجع طراحی و پیاده‌سازی رابط کاربری Server-Side Rendered سامانه داسا است. فناوری‌های مصوب این بخش Jinja2 برای HTML، Bootstrap RTL برای ساختار و رفتارهای آماده رابط، CSS بومی ماژولار و JavaScript بومی مبتنی بر ES Modules هستند.

## تصمیم‌های تثبیت‌شده

| موضوع | تصمیم |
|---|---|
| هویت بصری | Design System مشترک بین سایت عمومی و محیط مدیریت |
| Layout | مستقل برای Public، Auth، Workspace، Admin و Focused |
| پنل جانبی | Context Panel شرطی و مبتنی بر نیاز صفحه |
| تم | روشن و تاریک با توکن‌های CSS و ویژگی data-bs-theme |
| CSS و JavaScript | فایل‌های بومی ماژولار، بدون Node، Vite یا Bundler در مرحله فعلی |
| فونت فارسی | Vazirmatn با Fallback مناسب |
| HTML | Jinja2 و Server-Side Rendering |
| چارچوب رابط | Bootstrap RTL با نسخه دقیق و مجوز ثبت‌شده |

## اسناد
- [معماری رابط کاربری](ui-architecture.md)
- [راهنمای طراحی](ui-guidelines.md)
- [توکن‌های طراحی](design-tokens.md)
- [کاتالوگ کامپوننت‌ها](component-catalog.md)
- [سیستم Layout](layout-system.md)
- [قرارداد قالب‌های Jinja2](template-conventions.md)
- [معماری CSS](css-architecture.md)
- [معماری JavaScript](javascript-architecture.md)
- [طراحی واکنش‌گرا](responsive-design.md)
- [RTL و تایپوگرافی](rtl-and-typography.md)
- [دسترس‌پذیری](accessibility.md)
- [مدیریت منابع](asset-management.md)

## مرز مسئولیت
این اسناد فقط Presentation را تعریف می‌کنند. قواعد کسب‌وکار، احراز هویت، مجوزدهی، قیمت، وضعیت آزمون، تأیید پروژه و دسترسی به فایل خصوصی باید در Backend و ماژول مالک حوزه اجرا شوند. قالب فقط View Model و UI Context معتبر را نمایش می‌دهد.

## وضعیت
این معماری Foundation رابط را تعریف می‌کند. نسخه دقیق Bootstrap، فایل‌های باینری فونت، سیاست Cache در Production و جزئیات طراحی صفحه‌های تجاری باید در مراحل مربوط تأیید و تکمیل شوند.
