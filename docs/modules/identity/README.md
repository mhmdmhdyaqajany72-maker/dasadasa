# هویت و دسترسی

این پوشه Bounded Context identity در معماری Modular Monolith است. حساب کاربری، ورود، نشست‌ها و نقش‌های سراسری. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ثبت‌نام و فعال‌سازی
2. ورود و ایجاد نشست
3. تمدید/ابطال نشست
4. مدیریت نقش مدیر کل و ناظر

## داده‌های تحت مالکیت
- `UserAccount`
- `AuthSession`
- `GlobalRole`
- `RoleAssignment`

## قواعد محصول و دامنه
- بازدیدکننده می‌تواند بدون حساب بخش‌های عمومی را مشاهده کند؛ امکانات نیازمند حساب از مسیر Identity محافظت می‌شوند.
- نقش‌های سراسری فعلی مدیر کل، ناظر و کاربر عادی هستند.
- احراز هویت با مجوزدهی منبع‌محور یکسان نیست؛ دسترسی به فایل محرمانه یا جزئیات پروژه علاوه بر ورود، نیازمند بررسی مجوز همان منبع است.
- رمز عبور خام ذخیره یا ثبت لاگ نمی‌شود؛ نشست‌ها و توکن‌ها باید امکان انقضا و ابطال داشته باشند.

## ارتباط با سایر ماژول‌ها
- Profiles: نمایه حرفه‌ای
- Organizations: رکورد سازمان مستقل از حساب
- Projects و Assessments: مجوز منبع
- Notifications: اعلان حساب
- Audit: عملیات حساس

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
- روش تأیید ایمیل/شماره
- بازیابی حساب و MFA
- عمر توکن و نشست‌های هم‌زمان

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
