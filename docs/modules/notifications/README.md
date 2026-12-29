# اعلانات و یادآوری‌ها

این پوشه Bounded Context notifications در معماری Modular Monolith است. صندوق اعلان در پروفایل کاربر برای تغییر وضعیت، یادآوری و اقدام موردنیاز. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ایجاد اعلان ناشی از رویداد
2. نمایش صندوق
3. علامت‌گذاری خوانده‌شده
4. یادآوری آزمون/مسابقه/درخواست
5. ثبت نتیجه ارسال کانال خارجی

## داده‌های تحت مالکیت
- `UserNotification`
- `NotificationPreference`
- `NotificationDeliveryAttempt`

## قواعد محصول و دامنه
- هر کاربر ثبت‌نام‌شده صندوق اعلان مستقل دارد.
- اعلان منبع رخداد، متن، زمان، وضعیت خواندن و پیوند داخلی امن دارد.
- ایجاد اعلان از قرارداد Application/Event انجام می‌شود؛ دیگر ماژول‌ها جدول اعلان را دستکاری نمی‌کنند.
- ایمیل و پیامک کانال‌های ممکن‌اند اما ارائه‌دهنده/فعال‌سازی تصمیم باز است؛ inbox داخلی قطعی است.
- مهمان صندوق اعلان ندارد و درخواست او با اطلاعات تماس بیرون سامانه پیگیری می‌شود.

## ارتباط با سایر ماژول‌ها
- تمام ماژول‌ها از قرارداد اعلان
- Identity مالک صندوق
- Audit برای عملیات حساس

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
- کانال بیرونی و رضایت
- Retention و حذف
- تجمیع اعلان تکراری

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
