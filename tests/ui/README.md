# UI Tests

این پوشه تست‌های Foundation رابط کاربری را نگهداری می‌کند.

- test_template_environment.py: Compile قالب‌ها، مسیر Template و Autoescape.
- test_ui_context.py: Theme مجاز، Context Panel پیش‌فرض و داده‌های پوسته.
- test_static_mount.py: Mount شدن StaticFiles در مسیر نام‌گذاری‌شده.

تست‌های Browser، Responsive و Accessibility به مرحله‌ای موکول می‌شوند که صفحه‌های واقعی و فایل‌های Bootstrap/Vazirmatn در دسترس باشند. نتیجه اجرا‌نشده نباید موفق گزارش شود.
