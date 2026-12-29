# فایل‌ها و رسانه‌ها

این پوشه Bounded Context files در معماری Modular Monolith است. مدیریت فراداده، ذخیره باینری، ضمیمه، کنترل دسترسی و تحویل امن فایل. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. درخواست بارگذاری
2. اعتبارسنجی نوع/حجم
3. ذخیره Object Storage
4. ثبت فراداده
5. اتصال فایل به منبع
6. مجوز دانلود امن
7. نسخه و حذف منطقی

## داده‌های تحت مالکیت
- `StoredFile`
- `FileAttachment`
- `FileAccessPolicy`
- `UploadSession`
- `FileChecksum`

## قواعد محصول و دامنه
- باینری در MinIO/S3 و فراداده در PostgreSQL نگهداری می‌شود.
- فایل پیوست پروژه، گام، آموزش، آزمون، پاسخ، رزومه، مدرک و مسابقه از این ماژول عبور می‌کند.
- فایل محرمانه URL عمومی ندارد؛ مجوز در هر بار دانلود بررسی و URL کوتاه‌عمر صادر می‌شود.
- پسوند کافی نیست؛ MIME واقعی، اندازه، checksum و در صورت نیاز اسکن بدافزار بررسی شود.
- حذف پیوست با حذف فیزیکی باینری یکسان نیست؛ پاک‌سازی قابل ممیزی باشد.
- فایل باید مالک، منبع، سطح محرمانگی، اندازه، hash و وضعیت پردازش داشته باشد.

## ارتباط با سایر ماژول‌ها
- تمام ماژول‌ها مصرف‌کننده فایل
- Projects محرمانگی
- Collaboration رزومه
- Credentials تصویر مدرک
- Education/Competitions/Assessments رسانه و پاسخ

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
- سقف/فرمت، اسکن بدافزار، lifecycle، CDN و پردازش ویدئو

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
