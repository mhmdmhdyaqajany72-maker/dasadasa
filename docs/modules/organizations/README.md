# سازمان‌های حقوقی

این پوشه Bounded Context organizations در معماری Modular Monolith است. ثبت شرکت‌ها، دانشگاه‌ها، نهادها و اشخاص حقوقی قابل اتصال به سامانه. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ایجاد سازمان توسط مدیر/ناظر
2. ویرایش اطلاعات
3. ثبت اطلاعات تماس
4. بررسی و تأیید سازمان
5. اتصال به پروژه، حمایت یا مدرک

## داده‌های تحت مالکیت
- `LegalOrganization`
- `OrganizationContact`
- `OrganizationVerification`
- `OrganizationIdentifier`

## قواعد محصول و دامنه
- سازمان موجودیتی مستقل از حساب کاربری و پروفایل شخص است.
- ایجاد/ویرایش سازمان در اختیار مدیر کل و ناظر است.
- وجود رکورد سازمان لزوماً به معنی احراز حقوقی نیست؛ وضعیت تأیید جدا نگهداری می‌شود.
- شناسه‌های ثبتی و مدارک اثباتی محرمانه‌اند مگر سیاست دیگری تصویب شود.

## ارتباط با سایر ماژول‌ها
- Sponsorships حامی سازمانی
- Credentials حامی/صادرکننده مدرک
- Projects کارفرما/حامی
- Profiles و Identity افراد رابط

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
- کشور و انواع شناسه ثبتی
- مدارک و فرایند احراز

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
