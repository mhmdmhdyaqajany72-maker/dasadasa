# حمایت پروژه و حامیان

این پوشه Bounded Context sponsorships در معماری Modular Monolith است. دریافت پیشنهاد حمایت از شخص/سازمان و مدیریت محرمانگی حامیان و تأمین‌کنندگان. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ثبت پیشنهاد حمایت
2. ثبت اطلاعات تماس/جزئیات
3. بررسی مدیر/ناظر
4. اتصال به پروژه
5. نمایش تعداد حامیان عمومی
6. اعطای اجازه مشاهده اطلاعات حامی

## داده‌های تحت مالکیت
- `SponsorshipOffer`
- `SponsorReference`
- `SponsorshipType`
- `SponsorshipReview`
- `SponsorshipVisibilityGrant`

## قواعد محصول و دامنه
- در نسخه اول فقط پیشنهاد حمایت دریافت و مدیریت می‌شود؛ پرداخت، تحویل تجهیزات یا قرارداد خرید در سامانه انجام نمی‌شود.
- حامی می‌تواند شخص حقیقی یا حقوقی باشد.
- نوع‌ها شامل حمایت مالی، تجهیزات، زیرساخت، همکاری پروژه، بازاریابی/فروش، اعلام قصد/تضمین خرید و تأمین‌کننده است.
- ثبت اعلام قصد خرید/تضمین خرید فقط اعلام اولیه است؛ تأیید و جزئیات بعداً بیرون سامانه پیگیری می‌شود.
- اطلاعات حامی و فهرست تأمین‌کنندگان محرمانه است و فقط مدیر/ناظر می‌بیند مگر grant صریح به مشارکت‌کننده داده شود.
- تعداد حامیان عمومی می‌شود بدون افشای جزئیات.
- علاقه‌مندی، پیشنهاد، بررسی و تعهد بیرونی از هم تفکیک می‌شوند؛ فرم به‌تنهایی تضمین حقوقی/مالی نیست.

## ارتباط با سایر ماژول‌ها
- Profiles و Organizations حامی
- Projects مقصد
- Files مدارک پیشنهاد
- Notifications و Audit
- Payments خارج از دامنه نسخه اول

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
- نوع و سطح تعهد
- داده لازم برای شمارش عمومی
- نمایش نام حامی یا فقط تعداد

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
