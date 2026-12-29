# دوره‌ها و آموزش‌ها

این پوشه Bounded Context education در معماری Modular Monolith است. مدیریت دوره، قسمت، خرید، دسترسی محتوا و پیشرفت فراگیر. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ایجاد/انتشار دوره توسط مدیر یا ناظر
2. افزودن قسمت با عنوان، Markdown، ویدئو و پیوست
3. نمایش سه قسمت نخست رایگان
4. خرید دوره و اعطای دسترسی
5. ثبت پیشرفت و اتصال آزمون

## داده‌های تحت مالکیت
- `Course`
- `CoursePart`
- `CoursePrice`
- `CourseEntitlement`
- `LearningProgress`
- `CourseAssessmentLink`

## قواعد محصول و دامنه
- هر دوره چند قسمت دارد.
- سه قسمت اول هر دوره همیشه رایگان‌اند؛ قسمت‌های بعدی نیازمند حساب و حق دسترسی خریداری‌شده‌اند.
- پرداخت موفق بدون ثبت قابل اتکای entitlement نباید مشاهده محتوای پولی را آزاد کند.
- هر قسمت عنوان، توضیح Markdown، یک ویدئو و صفر یا چند پیوست دارد.
- آزمون می‌تواند به دوره متصل شود؛ قواعد الزام قبولی/ترتیب هنوز باید تصویب شود.

## ارتباط با سایر ماژول‌ها
- Payments سفارش و پرداخت
- Assessments آزمون‌های متصل
- Files ویدئو/پیوست
- ContentLinks پیوند بین محتوا
- Credentials مدرک آزمون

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
- دائمی یا مدت‌دار بودن خرید
- بسته/اشتراک
- شرط دسترسی آزمون متصل
- دانلود یا پخش آنلاین

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
