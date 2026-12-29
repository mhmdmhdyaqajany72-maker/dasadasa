# ویدئوهای کوتاه

این پوشه Bounded Context short_videos در معماری Modular Monolith است. کتابخانه اختصاصی کلیپ‌های کوتاه قابل مشاهده برای همه بازدیدکنندگان. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ثبت ویدئو
2. ثبت عنوان و توضیح
3. انتخاب thumbnail
4. انتشار/توقف انتشار
5. نمایش عمومی

## داده‌های تحت مالکیت
- `ShortVideo`
- `VideoAssetReference`
- `VideoPublication`

## قواعد محصول و دامنه
- ویدئوهای منتشرشده عمومی‌اند و مشاهده آن‌ها نیازمند حساب نیست.
- مدیریت و انتشار با مدیر کل و ناظر است.
- فایل رسانه‌ای در Files نگهداری می‌شود؛ این ماژول مرجع و فراداده را مالک است.
- حد، قالب، تبدیل، مدت و CDN باید پیش از بهره‌برداری تعیین شود.

## ارتباط با سایر ماژول‌ها
- Files برای ویدئو و thumbnail
- Notifications برای اعلان انتشار
- CMS فقط برای پیوند/نمایش انتخابی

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
- مدت، رزولوشن، زیرنویس، پردازش و CDN

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
