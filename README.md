# Dasadasa

اسکلت فنی سامانه آموزش، پروژه‌ها، همکاری و ارزیابی.

## معماری
این پروژه بر مبنای Modular Monolith، Clean Architecture و مفاهیم DDD در حد نیاز سازمان‌دهی شده است. برنامه یک واحد قابل استقرار است؛ ماژول‌ها مرزهای منطقی و مالکیت داده مستقل دارند و Microservice نیستند.

## فناوری‌های مبنا
Python، FastAPI، Uvicorn، Pydantic، SQLAlchemy 2.x، asyncpg، PostgreSQL، Alembic، Redis، MinIO، OpenSearch، HTTPX، APScheduler، Jinja2، Pytest، Ruff، Mypy و ابزارهای مشاهده‌پذیری مطابق PR1.

## شروع کار
1. Python نسخه سازگار با `pyproject.toml` و uv نصب کنید.
2. `.env.example` را به `.env` کپی کرده و تنظیمات محیط محلی را بررسی کنید.
3. `uv lock` و سپس `uv sync --all-groups` را اجرا کنید.
4. سرویس‌های محلی لازم را با Docker Compose بالا بیاورید.
5. بعد از تعریف اولین Migration، `uv run alembic upgrade head` را اجرا کنید.
6. برنامه را با `uv run uvicorn dasadasa.app.main:app --reload` اجرا کنید.

## وضعیت
این Commit فقط Foundation و ساختار پوشه‌ها، قراردادهای اولیه و مستندات است. مدل داده نهایی، Migrationها، احراز هویت عملیاتی، درگاه پرداخت و گردش‌های تجاری هنوز باید در وظایف جداگانه طراحی و پیاده‌سازی شوند. هیچ درگاه پرداخت، ارز، سیاست مالیاتی یا قانون تجاری تأییدنشده‌ای انتخاب نشده است.

## اسناد
از `docs/README.md` شروع کنید. مرجع نیازمندی محصول در `docs/product/requirements.md` و مرجع معماری در `docs/architecture/overview.md` است.
