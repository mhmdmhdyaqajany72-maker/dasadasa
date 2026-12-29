# پروفایل اشخاص و رزومه حرفه‌ای

این پوشه Bounded Context profiles در معماری Modular Monolith است. نگهداری پروفایل فرد و اطلاعات حرفه‌ای شبیه رزومه و شبکه کاری. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ایجاد و تکمیل پروفایل
2. ویرایش اطلاعات حرفه‌ای
3. ثبت سابقه کار/تحصیل
4. ثبت مهارت و نمونه‌کار
5. تنظیم سطح نمایش

## داده‌های تحت مالکیت
- `PersonProfile`
- `WorkExperience`
- `EducationRecord`
- `ProfessionalSkill`
- `PortfolioItem`
- `ProfileVisibility`

## قواعد محصول و دامنه
- پروفایل حرفه‌ای از اطلاعات احراز هویت جداست.
- ساختار نهایی فیلدهای رزومه هنوز تعیین نشده و باید توسعه‌پذیر و نسخه‌پذیر طراحی شود.
- فایل رزومه و نمونه‌کار از Files عبور می‌کند و سطح دسترسی آن مستقل از پروفایل عمومی است.
- اطلاعات تماس، رزومه و سوابق نباید بدون سیاست نمایش مصوب عمومی شوند.

## ارتباط با سایر ماژول‌ها
- Identity مالک حساب است
- Organizations مرجع اشخاص حقوقی است
- Collaboration برای رزومه درخواست
- Projects برای پروفایل مشارکت‌کننده
- Files مالک باینری رزومه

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
- فهرست فیلدهای رزومه و سطح نمایش
- چند رزومه یا پروفایل‌های تخصصی

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
