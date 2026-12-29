# قرارداد API

API عمومی زیر /api/v1 قرار می‌گیرد و OpenAPI تولیدشده از FastAPI قرارداد قابل مشاهده کلاینت است. Router فقط HTTP، validation اولیه، dependency و تبدیل response/error را انجام می‌دهد؛ Use Case در Application و invariant در Domain است. Pydantic از ORM مستقل می‌ماند. مجوز روی endpoint و download و در سطح منبع اعمال می‌شود. pagination محدود، sort/filter از allowlist، خطای یکنواخت، correlation ID و idempotency عملیات حساس الزامی‌اند. تغییر ناسازگار با نسخه جدید یا Deprecation مدیریت می‌شود.
