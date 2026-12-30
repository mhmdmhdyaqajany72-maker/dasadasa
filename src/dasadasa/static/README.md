# Static — راهنمای منابع استاتیک

## مسئولیت
این مسیر فقط منابع عمومی رابط کاربری را نگهداری می‌کند: CSS، JavaScript، فونت دارای مجوز، لوگو، آیکون و تصاویر عمومی رابط. FastAPI این پوشه را با نام route برابر static و URL پایه /static ارائه می‌کند.

## ساختار
- vendor/: کد و فایل‌های Vendor مانند Bootstrap RTL با نسخه دقیق.
- fonts/: فونت‌های مجاز؛ Vazirmatn خانواده اصلی فارسی.
- images/: لوگو، Placeholder و Illustration عمومی.
- icons/: آیکون‌ها یا Spriteهای مجاز.
- css/: توکن، Theme، Base، Component، Layout، Pattern، Module و Entrypoint.
- js/: Core، Component، رفتار ماژول، Page و Entrypoint.

## CSS
CSS بومی و قابل بارگذاری مستقیم مرورگر است. Entrypoint هر محیط ترتیب Token، Theme، Base، Component، Layout و Module را مشخص می‌کند. تمام کلاس‌های اختصاصی پیشوند dasa- دارند. ویژگی‌های Logical برای RTL ترجیح داده می‌شوند.

## JavaScript
JavaScript بومی با ES Modules استفاده می‌شود. هر محیط Entry Point مستقل دارد و فقط رفتارهای موردنیاز خود را وارد می‌کند. از Global Variable و دست‌کاری innerHTML با داده کاربر اجتناب شود. Bootstrap برای Modal، Offcanvas، Dropdown و Collapse مرجع رفتار آماده است.

## Bootstrap
Bootstrap RTL نسخه 5.3.9 باید با نسخه دقیق و مجوز MIT در مسیر vendor نگهداری شود. CSS RTL و Bundle JavaScript محلی‌اند و وابستگی CDN وجود ندارد. ارتقا باید با بررسی Release Notes، مسیر Asset، تست RTL/Theme و به‌روزرسانی مستندات انجام شود.

## Vazirmatn
Vazirmatn خانواده اصلی فارسی است. فایل‌های فونت در fonts/vazirmatn/ قرار می‌گیرند و مجوز بازتوزیع باید همراه آن‌ها باشد. تا زمان افزودن باینری مجاز، CSS از Tahoma و sans-serif به‌عنوان Fallback استفاده می‌کند.

## فایل‌های خصوصی
فایل Upload کاربر، رزومه، پاسخ آزمون، مدرک خصوصی، پیوست محرمانه پروژه و فایل پرداخت هرگز در این مسیر قرار نمی‌گیرد. ارائه آن‌ها از ماژول Files و با کنترل دسترسی انجام می‌شود.

## Cache و امنیت
سیاست Cache Production و نسخه‌گذاری Asset در زمان استقرار تعیین شود. فایل‌های تکراری یا Vendor قدیمی بدون ارزیابی حذف نشوند. CSP با منابع بارگذاری‌شده هم‌راستا باشد؛ Inline Script/Style جدید بدون بازبینی امنیتی افزوده نشود.
