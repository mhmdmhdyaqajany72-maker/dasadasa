# Database Migrations — نسخه‌بندی Schema

مدل‌سازی Code-first با SQLAlchemy 2.x و نسخه‌بندی با Alembic است. مدل ORM هر جدول فقط در Infrastructure ماژول مالک تعریف می‌شود. خروجی autogenerate پیشنهاد است و باید از نظر rename، drop، type conversion، index، constraint، default، data migration، lock و سازگاری نسخه برنامه دستی بازبینی شود. Migration مخرب، اجرای Production و حذف داده نیازمند تأیید صریح، backup قابل بازیابی و برنامه rollout است. در انتشار مرحله‌ای از Expand-and-Contract استفاده شود.
