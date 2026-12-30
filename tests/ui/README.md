# UI Tests

تست رابط شامل Compile قالب‌ها، Render صفحه با View Model ساختگی، Autoescape، Layout inheritance، UI Context، بارگذاری CSS/JS، رفتارهای قابل آزمون و عدم دسترسی Preview در Production است.

Fixtures این پوشه باید ساختگی و deterministic باشند. تست UI نباید به داده واقعی کاربر یا سرویس عملیاتی متصل شود. تست‌هایی که به مرورگر واقعی یا دیتابیس نیاز دارند باید در گروه مستقل و با پیش‌نیاز مشخص اجرا شوند.
