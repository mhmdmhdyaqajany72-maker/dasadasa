# سفارش، پرداخت و حق دسترسی

این پوشه Bounded Context payments در معماری Modular Monolith است. مدیریت سفارش دوره/آزمون، تراکنش، callback، بازپرداخت و اتصال پرداخت به مجوز. ماژول مالک معنای داده، قواعد دامنه، Use Caseها، رویدادها و قراردادهای عمومی حوزه خودش است؛ جدایی منطقی به معنی سرویس مستقل نیست.

## مسئولیت‌ها و سناریوها
1. ساخت سفارش
2. شروع پرداخت
3. اعتبارسنجی callback
4. تطبیق تراکنش
5. اعطای entitlement
6. ثبت بازپرداخت

## داده‌های تحت مالکیت
- `Order`
- `OrderLine`
- `PaymentTransaction`
- `PaymentProviderReference`
- `PaymentRefund`
- `IdempotencyRecord`

## قواعد محصول و دامنه
- Payments مالک سفارش و تراکنش است، نه مالک دوره/آزمون یا حق دسترسی آن‌ها.
- ارائه‌دهنده پرداخت، ارز، مالیات، کشور پذیرنده، فاکتور و بازپرداخت تصمیم باز هستند.
- callback باید امضا، مبلغ، ارز، شناسه سفارش و وضعیت را کنترل کند.
- پرداخت باید idempotent باشد؛ callback تکراری نباید دوباره دسترسی ایجاد کند.
- اعطای دسترسی از طریق Public Application Service ماژول Education/Assessments انجام می‌شود.
- اطلاعات کارت یا داده پرداخت حساس ذخیره نشود مگر با طراحی و مجوز انطباقی صریح.

## ارتباط با سایر ماژول‌ها
- Education برای entitlement دوره
- Assessments برای حق شرکت آزمون
- Identity پرداخت‌کننده
- Audit عملیات مالی
- Notifications نتیجه پرداخت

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
- درگاه، کشور، ارز، مالیات، فاکتور، لغو/بازپرداخت

موارد باز باید در docs/assumptions.md ثبت و قبل از تثبیت رفتار تجاری/مالی/امنیتی تصمیم‌گیری شوند. هیچ ماژولی مجاز نیست Repository یا ORM Model داخلی ماژول دیگری را import کند.
