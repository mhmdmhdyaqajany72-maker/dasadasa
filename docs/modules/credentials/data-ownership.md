# مدارک و اعتبارسنجی — مالکیت داده و قراردادها

## داده مالکیتی
- `CredentialTemplate`
- `IssuedCredential`
- `CredentialSponsor`
- `CredentialVerificationRecord`

PostgreSQL مرجع اصلی داده پایدار است. مدل ORM در Infrastructure همین ماژول نگهداری می‌شود. فایل باینری در Files/Object Storage است و این ماژول شناسه فایل، نقش پیوست و سیاست دسترسی را نگه می‌دارد.

## ارتباط بین‌ماژولی
- Assessments نتیجه معتبر
- Profiles دارنده
- Organizations و Profiles حامیان
- Files تصویر
- ContentLinks ارتباط محتوایی
- Audit وضعیت اعتبار

برای منابع بیرونی فقط شناسه پایدار و snapshot حداقلی لازم نگهداری شود. خواندن زنده از ماژول دیگر از Query/Public API انجام می‌شود. دسترسی مستقیم به جدول یا Repository آن ماژول ممنوع است. Foreign Key میان Bounded Contextها نیازمند ADR است.

## تراکنش و هم‌زمانی
تغییر داخل Aggregate در یک تراکنش انجام شود. ظرفیت، یکتایی و جلوگیری از درخواست تکراری با constraint، row lock یا optimistic concurrency متناسب محافظت شود. تراکنش هنگام تماس طولانی با سرویس خارجی باز نماند.

## طبقه‌بندی
- کد اعتبارسنجی یکتا و غیرقابل حدس باشد؛ صفحه عمومی فقط اطلاعات مجاز را نمایش دهد.

Retention، حذف منطقی و حذف فیزیکی با سیاست محصول و الزامات قانونی هماهنگ است؛ پرداخت، مدرک صادرشده و Audit نباید بی‌قاعده cascade delete شوند.
