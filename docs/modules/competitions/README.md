# مسابقه‌ها

این پوشه Bounded Context competitions در معماری Modular Monolith است. مدیریت مسابقه فردی با پنجره ثبت‌نام مستقل، ظرفیت نفرات و تحویل نهایی. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ایجاد/انتشار مسابقه
2. تنظیم پنجره ثبت‌نام
3. تنظیم شروع/پایان
4. تعیین ظرفیت نفرات
5. مشاهده معرفی عمومی
6. دسترسی شرکت‌کننده پس از شروع
7. نمایش متن/Markdown/تصویر/ویدئو
8. ارسال فایل پاسخ
9. قفل پاسخ

## داده‌های تحت مالکیت
- `Competition`
- `CompetitionRegistration`
- `CompetitionContent`
- `CompetitionSubmission`
- `CompetitionAsset`

## قواعد محصول و دامنه
- مسابقه‌ها فردی و ظرفیت بر اساس تعداد افراد ثبت‌نامی است.
- بازه ثبت‌نام از زمان اجرای مسابقه مستقل است.
- معرفی عمومی پیش از ثبت‌نام قابل مشاهده است؛ محتوای رقابت پس از شروع و برای شرکت‌کننده مجاز است.
- شرکت نیازمند حساب و ثبت‌نام موفق است.
- محتوا می‌تواند متن/Markdown/تصویر/ویدئو/پیوست داشته باشد.
- پس از ارسال نهایی و پایان مسابقه امکان ویرایش یا جایگزینی پاسخ وجود ندارد.
- ظرفیت در برابر ثبت‌نام هم‌زمان به‌صورت تراکنشی کنترل می‌شود.

## ارتباط با سایر ماژول‌ها
- Files محتوا و پاسخ
- Identity/Profiles شرکت‌کننده
- Payments در صورت پولی بودن (تصمیم باز)
- Notifications یادآوری
- Audit قفل و تصمیم

## ساختار چهارلایه
- Presentation: Router، Dependency و Pydantic Schema؛ فقط مرز HTTP.
- Application: Use Case، Service، DTO، Port، Query و مدیریت تراکنش.
- Domain: Entity، Value Object، Enum، Event، Policy، Domain Service و Repository Protocol مستقل از فناوری.
- Infrastructure: SQLAlchemy Model، Repository Implementation، Mapper و Adapter.

## امنیت و مجوز
مجوز سمت سرور و در سطح منبع و عملیات بررسی می‌شود. نقش‌های پایه مدیر کل، ناظر و کاربر عادی‌اند؛ دسترسی ویژه مانند خریدار دوره یا مشارکت‌کننده تأییدشده پروژه رابطه منبعی است نه نقش سراسری. فایل محرمانه با شناسه فایل به‌تنهایی قابل دانلود نیست.

## تست و تحویل
تست Domain/Use Case در tests/unit، قرارداد HTTP و مجوز در tests/api، تعامل زیرساخت در tests/integration و سفر کاربر در tests/e2e قرار می‌گیرد. داده‌ها synthetic هستند. کنترل کیفیت شامل Ruff، Mypy، Pytest، coverage، بررسی Migration و قرارداد API است.

## مستندات تفصیلی
- [overview](overview.md)
- [domain-model](domain-model.md)
- [use-cases](use-cases.md)
- [data-ownership](data-ownership.md)
- [api](api.md)
- [authorization](authorization.md)
- [events](events.md)
- [testing](testing.md)
- [operations](operations.md)

## تصمیم‌های باز
- هزینه‌دار یا رایگان بودن
- ثبت‌نام تا تکمیل ظرفیت یا قرعه‌کشی
- سیاست داوری و اعلام برنده

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
