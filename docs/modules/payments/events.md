# سفارش، پرداخت و حق دسترسی — رویدادهای دامنه

## رویدادهای پیشنهادی
- `OrderCreated` — پس از ثبت موفق واقعیت مربوط منتشر شود.
- `PaymentInitiated` — پس از ثبت موفق واقعیت مربوط منتشر شود.
- `PaymentSucceeded` — پس از ثبت موفق واقعیت مربوط منتشر شود.
- `PaymentFailed` — پس از ثبت موفق واقعیت مربوط منتشر شود.
- `RefundRequested` — پس از ثبت موفق واقعیت مربوط منتشر شود.
- `RefundCompleted` — پس از ثبت موفق واقعیت مربوط منتشر شود.

Event رخداد کامل‌شده است، نه فرمان. payload باید event_id، event_type، schema_version، occurred_at، aggregate_id و حداقل داده لازم را داشته باشد. token، اطلاعات تماس حساس و فایل خام نباید وارد پیام شوند.

اگر رویداد با تغییر PostgreSQL باید قابل اتکا باشد، Outbox در همان تراکنش ثبت و dispatcher مستقل تحویل می‌دهد. مصرف‌کننده با event_id idempotent می‌شود. retry محدود با backoff و مسیر بررسی پیام معیوب لازم است. عملیات فوری با Application Service انجام می‌شود؛ همه ارتباط‌ها event نمی‌شوند.
