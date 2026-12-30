# JavaScript Architecture

JavaScript بومی و مبتنی بر ES Modules است؛ Node، npm یا Bundler در مرحله فعلی لازم نیست.

- core/: ابزارهای DOM، HTTP، CSRF، Theme، اعتبارسنجی و فرم.
- components/: تعامل عمومی Sidebar، Context Panel، Toast و Overlay.
- modules/: رفتار متعلق به یک حوزه.
- pages/: هماهنگی رفتار صفحه خاص.
- entrypoints/: بارگذاری منابع هر محیط.

از Global Variable و دست‌کاری innerHTML با داده کاربر اجتناب کنید. برای متن از textContent استفاده شود. خطای Fetch باید یکسان مدیریت شود. درخواست تغییردهنده CSRF Token معتبر می‌خواهد. Bootstrap رفتار Modal، Dropdown، Offcanvas و Collapse را ارائه می‌کند؛ نسخه موازی نسازید.

JavaScript مرجع حقیقت قیمت، زمان آزمون، ظرفیت مسابقه، مجوز و وضعیت پرداخت نیست. این قواعد باید در Backend اعتبارسنجی شوند.
