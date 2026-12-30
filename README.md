# داسا | سامانه آموزش، پروژه، همکاری و ارزیابی

داسا بستری یکپارچه برای آموزش، توسعه پروژه، همکاری تخصصی، حمایت از پروژه‌ها، مسابقه، آزمون، گواهینامه و هویت حرفه‌ای اشخاص و سازمان‌هاست.

این مخزن با معماری **Modular Monolith** و فناوری‌های Python، FastAPI، Jinja2، SQLAlchemy 2.x و PostgreSQL توسعه می‌یابد. رابط کاربری به‌صورت Server-Side Rendered است و از Bootstrap RTL، CSS بومی و JavaScript مبتنی بر ES Modules استفاده می‌کند.

## وضعیت پروژه
- معماری و ساختار اولیه ماژول‌ها تعریف شده است.
- Foundation رابط شامل Layoutها، Design Tokens، اجزای مشترک و Entrypointهاست.
- صفحات تجاری به‌تدریج و همراه با معیار پذیرش و تست تکمیل می‌شوند.
- داده‌های Preview فقط برای آزمایش رابط در local/test هستند و داده واقعی محصول محسوب نمی‌شوند.
- وجود فایل یا پوشه به معنی تکمیل رفتار تجاری آن نیست.

## فناوری‌ها
| حوزه | فناوری |
|---|---|
| Runtime | Python 3.12 تا 3.13 |
| Web | FastAPI و Uvicorn |
| Template | Jinja2 و SSR |
| UI Framework | Bootstrap RTL 5.3.9 |
| Frontend | CSS بومی و JavaScript ES Modules |
| Validation | Pydantic 2 |
| ORM و Database | SQLAlchemy 2.x، asyncpg و PostgreSQL |
| Migration | Alembic |
| Cache / Rate Limit | Redis |
| File Storage | MinIO |
| Tests | pytest، pytest-asyncio و pytest-cov |
| Quality | Ruff و Mypy |

در مرحله فعلی Node.js، npm، Vite، Sass، Tailwind یا Bundler جدیدی به فرایند فرانت‌اند اضافه نشده است.

## ساختار اصلی
```text
src/dasadasa/
├── app/web/
│   ├── preview/             # صفحات و داده ساختگی توسعه
│   ├── context.py           # UI Context مشترک
│   ├── templating.py        # Jinja2
│   └── static.py            # منابع عمومی
├── core/                    # تنظیمات و زیرساخت مشترک
├── modules/                 # Bounded Contextها
├── shared/                  # قراردادهای مشترک محدود
├── templates/
│   ├── layouts/
│   ├── shared/
│   ├── modules/
│   └── preview/
└── static/
    ├── css/
    ├── js/
    ├── fonts/
    ├── icons/
    ├── images/
    └── vendor/
```
شرح تفصیلی فایل‌ها در [برنامه فرانت‌اند](docs/design/frontend-implementation-plan.md) آمده است.

## محیط توسعه
1. Python سازگار با `.python-version` و ابزار uv را نصب کنید.
2. فایل محیط را بسازید:
   ```bash
   cp .env.example .env
   ```
3. وابستگی‌ها را نصب کنید:
   ```bash
   uv sync --all-groups
   ```
4. سرویس‌های محلی لازم را اجرا کنید:
   ```bash
   docker compose up -d postgres redis
   ```
5. برنامه را اجرا کنید:
   ```bash
   uv run uvicorn dasadasa.app.main:app --reload
   ```

در صورتی که دیتابیس هنوز Migration معتبر ندارد، مسیرهای وابسته به دیتابیس آماده استفاده عملیاتی نیستند. Preview رابط کاربری به دیتابیس نیاز ندارد.

## پیش‌نمایش رابط کاربری
در تنظیمات local یا test، صفحه نمونه پنل مدیریت در مسیر زیر قابل مشاهده است:
```text
/_preview/admin/dashboard
```
این مسیر صرفاً برای توسعه و بازبینی UI است، در OpenAPI نمایش داده نمی‌شود و در محیط‌های غیر از local/test ثبت نمی‌شود. اطلاعات آن ساختگی و در حافظه برنامه تولید می‌شوند. آن را به‌عنوان پنل عملیاتی یا منبع داده واقعی استفاده نکنید.

## آزمون و کنترل کیفیت
```bash
uv run pytest
uv run pytest tests/ui -q
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest --cov=dasadasa --cov-branch
```
تست‌هایی که به PostgreSQL یا Redis نیاز دارند باید با سرویس اختصاصی تست اجرا شوند. تستی که اجرا نشده است نباید موفق گزارش شود.

## اصول توسعه رابط
- Route داده را از Application می‌گیرد و View Model آماده می‌کند.
- Template فقط Presentation است؛ دسترسی مستقیم به ORM، Repository یا منطق Domain ممنوع است.
- CSS و JavaScript هر محیط از Entrypoint مستقل بارگذاری می‌شوند.
- اجزای مشترک در `templates/shared` نگهداری می‌شوند.
- فایل خصوصی کاربر در Static عمومی قرار نمی‌گیرد.
- اعتبارسنجی، احراز هویت، مجوز، CSRF و قواعد تجاری در Backend اعمال می‌شوند.
- داده Preview نباید به Production یا پایگاه داده واقعی منتقل شود.

## اسناد مرجع
- [فهرست اسناد](docs/README.md)
- [نیازمندی‌های محصول](docs/product/requirements.md)
- [معماری کلان](docs/architecture/overview.md)
- [معماری رابط کاربری](docs/design/README.md)
- [برنامه کامل فرانت‌اند](docs/design/frontend-implementation-plan.md)
- [ساختار پنل مدیریت](docs/design/admin-workspace.md)
- [داده‌های Preview](docs/design/preview-data.md)
- [نقشه راه](docs/roadmap.md)
- [فرضیات و تصمیم‌های باز](docs/assumptions.md)

## مشارکت
پیش از افزودن صفحه، ماژول مالک، نوع Layout، View Model، CSS/JS موردنیاز، حالت‌های خالی/خطا و معیار پذیرش آن را مشخص کنید. تغییر معماری، قرارداد عمومی، امنیت، داده یا انتشار عملیاتی تابع فرایند تأیید پروژه است. جزئیات در [CONTRIBUTING.md](CONTRIBUTING.md) و مستندات پروژه قرار دارد.
