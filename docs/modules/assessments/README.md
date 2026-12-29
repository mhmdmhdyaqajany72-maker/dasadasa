# آزمون‌ها و ارزیابی

این پوشه Bounded Context assessments در معماری Modular Monolith است. طراحی آزمون چندمرحله‌ای، بانک سؤال، انتخاب تصادفی، زمان‌سنجی، پاسخ و ارزیابی. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ایجاد آزمون و اتصال به دوره
2. ساخت مرحله و بانک سؤال
3. ثبت سؤال چهارگزینه‌ای/متنی/فایل
4. انتخاب تصادفی یک سؤال از هر مرحله در هر تلاش
5. ثبت پاسخ
6. پایان زمان
7. تصحیح خودکار
8. ارزیابی دستی
9. تأیید نتیجه توسط یک مدیر/ناظر
10. اعمال cooldown سه‌روزه

## داده‌های تحت مالکیت
- `Assessment`
- `AssessmentStage`
- `QuestionBankItem`
- `QuestionOption`
- `AssessmentAttempt`
- `AttemptQuestion`
- `Answer`
- `Evaluation`
- `AssessmentAccess`

## قواعد محصول و دامنه
- هر آزمون یک یا چند مرحله دارد و هر مرحله بانک سؤال مستقل دارد.
- در هر تلاش، از بانک هر مرحله یک سؤال تصادفی انتخاب می‌شود؛ انتخاب همان تلاش باید ثابت و قابل ممیزی باشد.
- آزمون زمان‌دار است؛ مدت، آغاز و deadline در زمان شروع snapshot می‌شوند.
- آزمون ممکن است رایگان یا پولی باشد؛ حق شرکت مستقل از حق مشاهده دوره است.
- اگر همه سؤال‌ها چهارگزینه‌ای باشند، تصحیح خودکار و نمایش فوری مجاز است.
- در آزمون ترکیبی، نتیجه کل تا پایان ارزیابی و تأیید یک مدیر یا ناظر مخفی می‌ماند؛ یک تأیید کافی است.
- تلاش مجدد زودتر از سه روز مجاز نیست؛ نقطه شروع دقیق این بازه باید تعیین شود.
- تغییر بانک سؤال نباید Attempt قبلی را بازنویسی کند.

## ارتباط با سایر ماژول‌ها
- Education پیوند دوره
- Payments آزمون پولی
- Files پاسخ و پیوست
- Credentials صدور مدرک
- Identity شرکت‌کننده/طراح
- Audit تغییر سؤال و تأیید نمره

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
- حدنصاب، وزن مراحل، تعداد تلاش، مبنای cooldown، تقلب، نمره منفی، امکان بازبینی

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
