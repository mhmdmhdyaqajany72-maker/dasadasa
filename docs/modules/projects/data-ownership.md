# پروژه‌ها و گردش‌کار اجرایی — مالکیت داده و قراردادها

## داده مالکیتی
- `Project`
- `ProjectPublicSummary`
- `ProjectConfidentialSection`
- `ProjectParticipant`
- `ProjectRoleAssignment`
- `ProjectStep`
- `StepSubmission`
- `StepReview`
- `ProjectFinalReview`

PostgreSQL مرجع اصلی داده پایدار است. مدل ORM در Infrastructure همین ماژول نگهداری می‌شود. فایل باینری در Files/Object Storage است و این ماژول شناسه فایل، نقش پیوست و سیاست دسترسی را نگه می‌دارد.

## ارتباط بین‌ماژولی
- Collaboration درخواست مشارکت
- Identity/Profiles کاربر و نقش
- Files پیوست عمومی/محرمانه
- Sponsorships حمایت و شمارش
- Organizations حامی سازمانی
- ContentLinks پیش‌نیاز آموزش
- Notifications اعلان
- Audit تاریخچه

برای منابع بیرونی فقط شناسه پایدار و snapshot حداقلی لازم نگهداری شود. خواندن زنده از ماژول دیگر از Query/Public API انجام می‌شود. دسترسی مستقیم به جدول یا Repository آن ماژول ممنوع است. Foreign Key میان Bounded Contextها نیازمند ADR است.

## تراکنش و هم‌زمانی
تغییر داخل Aggregate در یک تراکنش انجام شود. ظرفیت، یکتایی و جلوگیری از درخواست تکراری با constraint، row lock یا optimistic concurrency متناسب محافظت شود. تراکنش هنگام تماس طولانی با سرویس خارجی باز نماند.

## طبقه‌بندی
- عنوان، خلاصه، وضعیت و تعداد حامیان می‌توانند عمومی باشند؛ جزئیات و فایل‌ها بر اساس شرط ثبت‌نام و مجوز کنترل می‌شوند.
- پیوست محرمانه مجوز مجزا دارد و تأیید ناظر برای دسترسی ثبت می‌شود.
- گام می‌تواند چند فایل داشته باشد؛ بررسی، تأیید، رد و اصلاح تاریخچه غیرقابل حذف می‌سازد.

Retention، حذف منطقی و حذف فیزیکی با سیاست محصول و الزامات قانونی هماهنگ است؛ پرداخت، مدرک صادرشده و Audit نباید بی‌قاعده cascade delete شوند.
