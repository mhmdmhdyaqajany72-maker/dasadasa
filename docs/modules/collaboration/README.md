# فرم‌ها و درخواست‌های همکاری

این پوشه Bounded Context collaboration در معماری Modular Monolith است. ساخت فرم‌های ساده و مستقل توسط مدیر/ناظر و دریافت و بررسی درخواست مهمان یا عضو. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ساخت فرم مستقل
2. افزودن فیلد متن/dropdown/checkbox/فایل
3. انتشار نسخه
4. ثبت درخواست مهمان
5. ثبت درخواست عضو
6. بررسی/رد/تأیید/درخواست اطلاعات
7. نمایش وضعیت به کاربر ثبت‌نام‌شده

## داده‌های تحت مالکیت
- `FormDefinition`
- `FormVersion`
- `FormField`
- `RequestSubmission`
- `RequestAttachment`
- `RequestReview`

## قواعد محصول و دامنه
- نوع‌های فعلی: تعریف پروژه جدید، راهبری، نظارت، بازاریابی و فروش، همکاری در پروژه همراه رزومه.
- هر عنوان فرم مستقل است؛ موتور فرم مشترک ولی فیلدها/پاسخ‌ها مستقل‌اند.
- مدیر کل و ناظر فرم می‌سازند و فیلدهای ساده را اضافه/حذف می‌کنند.
- فیلد شرطی در نسخه فعلی نیاز نیست.
- نسخه فرم هنگام ثبت پاسخ ثابت می‌شود.
- مهمان می‌تواند درخواست ارسال کند؛ بدون حساب tracking پنلی ندارد و در صورت ارائه تماس، بیرون سامانه پیگیری می‌شود.
- عضو می‌تواند وضعیت درخواست خودش را ببیند.
- پیوست از Files عبور می‌کند و دسترسی تابع مالکیت و نقش بررسی‌کننده است.

## ارتباط با سایر ماژول‌ها
- Projects برای مشارکت تأییدشده
- Profiles/Identity درخواست عضو
- Files رزومه و ضمیمه
- Notifications اعلان عضو
- Audit تصمیم بررسی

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
- نگهداری درخواست مهمان، ضداسپم، مدت نگهداری، فیلد تماس و رضایت

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
