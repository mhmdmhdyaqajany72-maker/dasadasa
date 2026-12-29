# مدارک و اعتبارسنجی

این پوشه Bounded Context credentials در معماری Modular Monolith است. صدور مدارک قابل پیگیری بر اساس نتیجه معتبر آزمون و نگهداری سابقه اعتبار. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. تعریف قالب
2. صدور پس از قبولی/تأیید
3. ثبت تصویر/عنوان/توضیح
4. اتصال حامی حقیقی/حقوقی
5. شناسه اعتبارسنجی
6. صفحه اعتبارسنجی
7. تعلیق/لغو

## داده‌های تحت مالکیت
- `CredentialTemplate`
- `IssuedCredential`
- `CredentialSponsor`
- `CredentialVerificationRecord`

## قواعد محصول و دامنه
- مدرک یک رکورد پایدار مستقل از آزمون است و صدور آن به نتیجه معتبر متصل می‌شود.
- مدرک تصویر، عنوان، متن توضیح و حامیان دارد.
- حامی می‌تواند شخص یا سازمان باشد؛ نمایش هویت حامی باید کنترل شود.
- کد اعتبارسنجی یکتا و غیرقابل حدس باشد؛ صفحه عمومی فقط اطلاعات مجاز را نمایش دهد.
- صدور مجدد، تصحیح، تعلیق و ابطال تاریخچه دارد؛ حذف فیزیکی مدرک صادرشده مجاز نیست مگر سیاست نگهداری.

## ارتباط با سایر ماژول‌ها
- Assessments نتیجه معتبر
- Profiles دارنده
- Organizations و Profiles حامیان
- Files تصویر
- ContentLinks ارتباط محتوایی
- Audit وضعیت اعتبار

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
- حدنصاب و تأیید خودکار/دستی
- اعتبار زمانی، نمایش نام دارنده، امضای دیجیتال یا QR

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
