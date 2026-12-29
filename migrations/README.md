# راهنمای Migration

تمام تغییرات Schema باید با Alembic و در قالب Migration نسخه‌بندی شوند. مدل‌های SQLAlchemy مرجع Code-first هستند. Migrationهای مخرب نیازمند تحلیل ریسک، روش بازگشت و تأیید صریح هستند. Migration عملیاتی بدون مجوز اجرا نمی‌شود.
