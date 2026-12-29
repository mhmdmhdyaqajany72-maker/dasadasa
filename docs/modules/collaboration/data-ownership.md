# فرم‌ها و درخواست‌های همکاری — مالکیت داده و قراردادها

## داده مالکیتی
- `FormDefinition`
- `FormVersion`
- `FormField`
- `RequestSubmission`
- `RequestAttachment`
- `RequestReview`

PostgreSQL مرجع اصلی داده پایدار است. مدل ORM در Infrastructure همین ماژول نگهداری می‌شود. فایل باینری در Files/Object Storage است و این ماژول شناسه فایل، نقش پیوست و سیاست دسترسی را نگه می‌دارد.

## ارتباط بین‌ماژولی
- Projects برای مشارکت تأییدشده
- Profiles/Identity درخواست عضو
- Files رزومه و ضمیمه
- Notifications اعلان عضو
- Audit تصمیم بررسی

برای منابع بیرونی فقط شناسه پایدار و snapshot حداقلی لازم نگهداری شود. خواندن زنده از ماژول دیگر از Query/Public API انجام می‌شود. دسترسی مستقیم به جدول یا Repository آن ماژول ممنوع است. Foreign Key میان Bounded Contextها نیازمند ADR است.

## تراکنش و هم‌زمانی
تغییر داخل Aggregate در یک تراکنش انجام شود. ظرفیت، یکتایی و جلوگیری از درخواست تکراری با constraint، row lock یا optimistic concurrency متناسب محافظت شود. تراکنش هنگام تماس طولانی با سرویس خارجی باز نماند.

## طبقه‌بندی
- پیوست از Files عبور می‌کند و دسترسی تابع مالکیت و نقش بررسی‌کننده است.

Retention، حذف منطقی و حذف فیزیکی با سیاست محصول و الزامات قانونی هماهنگ است؛ پرداخت، مدرک صادرشده و Audit نباید بی‌قاعده cascade delete شوند.
