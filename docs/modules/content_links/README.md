# پیوندهای بین‌بخشی

این پوشه Bounded Context content_links در معماری Modular Monolith است. مدیریت روابط محتوایی بین آموزش، پروژه، آزمون، مدرک، خبر، ویدئو، شخص و سازمان. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ایجاد پیوند
2. اعتبارسنجی منبع مقصد
3. نمایش منابع مرتبط
4. حذف/غیرفعال‌سازی

## داده‌های تحت مالکیت
- `ContentLink`
- `ResourceReference`
- `LinkRelation`

## قواعد محصول و دامنه
- مالکیت منبع در ماژول اصلی می‌ماند؛ این ماژول فقط رابطه/ارجاع را نگه می‌دارد.
- ارجاع با شناسه پایدار و نوع منبع انجام می‌شود و Foreign Key اجباری میان همه دامنه‌ها ساخته نمی‌شود.
- نمایش پیوند مجوز مقصد را دور نمی‌زند؛ مقصد هنگام بازشدن دوباره authorization می‌کند.
- روابط پیش‌نیاز آموزش، آزمون مرتبط، حامی، پروژه مرتبط و مدرک مرتبط نوع‌دارند.
- همه روابط متقارن یا دوطرفه نیستند.

## ارتباط با سایر ماژول‌ها
- مصرف‌کننده عمومی همه ماژول‌ها
- مالک مقصد برای وجود/نمایش از Query عمومی استفاده می‌کند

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
- انواع روابط و سطح اختیار مدیریت پیوند

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
