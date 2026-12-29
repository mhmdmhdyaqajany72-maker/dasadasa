# ممیزی و تاریخچه تصمیم‌ها

این پوشه Bounded Context audit در معماری Modular Monolith است. ثبت تغییرات مدیریتی، تصمیم نظارتی، رخداد حساس و زنجیره قابل پیگیری. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ثبت تصمیم تأیید/رد
2. ثبت تغییر نقش/دسترسی
3. ثبت تغییر پروژه/گام/آزمون/مدرک
4. جست‌وجوی مجاز
5. ثبت علت و زمان

## داده‌های تحت مالکیت
- `AuditRecord`
- `ReviewDecision`
- `ActorReference`
- `ChangeSnapshot`

## قواعد محصول و دامنه
- تغییر حساس actor، زمان، منبع، action، نتیجه و correlation ID دارد.
- تصمیم review مرجع تصمیم‌گیرنده و زمان دارد؛ الزام ثبت دلیل برای هر نوع تصمیم تصویب شود.
- Audit append-only است؛ کاربر عادی سابقه را ویرایش/حذف نمی‌کند.
- رمز، token، فایل خام و داده شخصی غیرضروری وارد audit payload نمی‌شود.
- گزارش ممیزی محدود به افراد مجاز است و دسترسی آن نیز قابل ممیزی است.

## ارتباط با سایر ماژول‌ها
- تمام ماژول‌ها از قرارداد Audit
- Identity شناسه actor و نقش
- Projects/Assessments/Collaboration تصمیم‌ها
- Files تغییر مجوز فایل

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
- مدت نگهداری و سطح دسترسی
- hash-chain یا امضای tamper-evident

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
