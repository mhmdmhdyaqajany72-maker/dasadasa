# Preview Data Fixtures

هر فایل، داده ساختگی و deterministic یک حوزه را برای نمایش فرانت‌اند تولید می‌کند. این توابع به دیتابیس، Redis، ماژول دامنه، فایل واقعی یا سرویس خارجی متصل نمی‌شوند. شناسه‌ها و اشخاص کاملاً نمونه هستند.

## فایل‌ها
- dashboard.py: شاخص‌ها، فعالیت‌ها و میانبرهای خانه مدیریت.
- profiles.py و organizations.py: نمونه پروفایل و سازمان.
- cms.py و education.py: محتوای عمومی و دوره/قسمت.
- projects.py و collaboration.py: پروژه، گام و درخواست همکاری.
- sponsorships.py: پیشنهاد حمایت.
- assessments.py و competitions.py: آزمون و مسابقه.
- notifications.py و payments.py و credentials.py: نماهای مرتبط با عضو.

Fixture نباید در محیط عملیاتی یا Seed دیتابیس اجرا شود. برای تست رفتار تجاری از تست‌های Domain/Application/Integration مستقل استفاده کنید.
