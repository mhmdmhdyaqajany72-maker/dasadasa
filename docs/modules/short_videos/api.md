# ویدئوهای کوتاه — قرارداد API

API عمومی زیر /api/v1 و با FastAPI تعریف می‌شود. این سند endpointهای مفهومی را مشخص می‌کند؛ path و schema نهایی باید در کد/OpenAPI تثبیت شوند.

## عملیات
- ثبت ویدئو
- ثبت عنوان و توضیح
- انتخاب thumbnail
- انتشار/توقف انتشار
- نمایش عمومی

## قواعد قرارداد
- ورودی/خروجی با Pydantic و مستقل از ORM.
- Authentication و مجوز منبعی در سرور.
- pagination محدود و sort/filter از allowlist.
- خطای یکنواخت و correlation ID.
- عملیات حساس با Idempotency Key یا کنترل تکرار دامنه‌ای.
- فقط فیلدهای مجاز در response؛ عدم افشای داده خصوصی.

تغییر حذف/تغییر معنای فیلد یا endpoint ناسازگار است؛ نسخه جدید یا فرایند Deprecation و تأیید لازم است. OpenAPI و Contract Test همراه تغییر به‌روز می‌شوند.
