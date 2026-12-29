# پروفایل اشخاص و رزومه حرفه‌ای — عملیات و پایش

تنظیمات از pydantic-settings و Environment می‌آیند. Secret در Git یا README نیست. هر عملیات مهم correlation_id و شناسه منبع دارد. لاگ structured outcome، error code و duration را ثبت و password/token/داده شخصی غیرضروری را حذف می‌کند.

Timeout و retry محدود برای خطای transient؛ retry فقط برای عملیات idempotent یا دارای idempotency key. کار طولانی از HTTP جدا شود. Migration با Alembic روی محیط آزمایش بررسی؛ Production نیازمند تأیید انسانی. تغییر مخرب به backup، rollback/forward fix و Expand-and-Contract نیاز دارد.

شاخص‌ها: نرخ عملیات، نرخ خطا، P95، timeout، conflict، سلامت adapter، outbox lag و وضعیت job. Runbook اختلال و بازیابی به‌روز باشد.

## وابستگی‌ها
- Identity مالک حساب است
- Organizations مرجع اشخاص حقوقی است
- Collaboration برای رزومه درخواست
- Projects برای پروفایل مشارکت‌کننده
- Files مالک باینری رزومه
