# مسابقه‌ها — مالکیت داده و قراردادها

## داده مالکیتی
- `Competition`
- `CompetitionRegistration`
- `CompetitionContent`
- `CompetitionSubmission`
- `CompetitionAsset`

PostgreSQL مرجع اصلی داده پایدار است. مدل ORM در Infrastructure همین ماژول نگهداری می‌شود. فایل باینری در Files/Object Storage است و این ماژول شناسه فایل، نقش پیوست و سیاست دسترسی را نگه می‌دارد.

## ارتباط بین‌ماژولی
- Files محتوا و پاسخ
- Identity/Profiles شرکت‌کننده
- Payments در صورت پولی بودن (تصمیم باز)
- Notifications یادآوری
- Audit قفل و تصمیم

برای منابع بیرونی فقط شناسه پایدار و snapshot حداقلی لازم نگهداری شود. خواندن زنده از ماژول دیگر از Query/Public API انجام می‌شود. دسترسی مستقیم به جدول یا Repository آن ماژول ممنوع است. Foreign Key میان Bounded Contextها نیازمند ADR است.

## تراکنش و هم‌زمانی
تغییر داخل Aggregate در یک تراکنش انجام شود. ظرفیت، یکتایی و جلوگیری از درخواست تکراری با constraint، row lock یا optimistic concurrency متناسب محافظت شود. تراکنش هنگام تماس طولانی با سرویس خارجی باز نماند.

## طبقه‌بندی
- معرفی عمومی پیش از ثبت‌نام قابل مشاهده است؛ محتوای رقابت پس از شروع و برای شرکت‌کننده مجاز است.

Retention، حذف منطقی و حذف فیزیکی با سیاست محصول و الزامات قانونی هماهنگ است؛ پرداخت، مدرک صادرشده و Audit نباید بی‌قاعده cascade delete شوند.
