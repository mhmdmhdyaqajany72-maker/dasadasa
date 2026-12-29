# مدیریت محتوای عمومی، خانه، اخبار و رویدادها

این پوشه Bounded Context cms در معماری Modular Monolith است. مدیریت صفحه خانه، معرفی سامانه، صفحات محتوایی، اخبار و رویدادها. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ایجاد صفحه معرفی
2. ویرایش و پیش‌نمایش
3. انتشار/لغو انتشار خبر
4. ثبت رویداد
5. نمایش عمومی

## داده‌های تحت مالکیت
- `PublicPage`
- `NewsArticle`
- `Event`
- `Publication`
- `ContentRevision`

## قواعد محصول و دامنه
- اخبار و رویدادها کاملاً عمومی و بدون ثبت‌نام قابل مشاهده‌اند.
- ایجاد و تغییر محتوای مدیریتی فقط برای مدیر کل و ناظر مجاز است.
- پیش‌نویس، زمان انتشار و زمان پایان نمایش از هم تفکیک شوند.
- Markdown/HTML هنگام نمایش پاک‌سازی شود تا XSS ایجاد نکند.

## ارتباط با سایر ماژول‌ها
- Files برای تصویر/ضمیمه
- ContentLinks برای پیوند به آموزش/پروژه/مسابقه/سازمان
- Notifications برای اعلان رویداد در صورت نیاز
- ShortVideos مالک ویدئو است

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
- زمان‌بندی انتشار
- فیلدهای دقیق رویداد و ثبت‌نام احتمالی

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
