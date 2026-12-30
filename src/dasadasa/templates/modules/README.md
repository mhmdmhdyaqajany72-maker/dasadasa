# Module Templates

قالب‌های اختصاصی هر Bounded Context در این پوشه نگهداری می‌شوند. نام پوشه باید با نام ماژول در src/dasadasa/modules/ یکسان باشد.

ساختار در صورت نیاز:
- public/: صفحات بدون ورود.
- workspace/: صفحات کاربر واردشده.
- admin/: صفحات مدیریتی و نظارتی.

این زیرپوشه‌ها فقط در صورت وجود صفحه واقعی ایجاد می‌شوند. هر صفحه از Layout مناسب ارث می‌برد، View Model مستقل دریافت می‌کند و از Shared Components استفاده می‌کند. قالب یک ماژول نباید Template خصوصی ماژول دیگر را Include کند.

ماژول‌های فعلی: identity، profiles، organizations، cms، short_videos، education، projects، collaboration، sponsorships، competitions، assessments، credentials، payments، notifications، audit، files و content_links.
