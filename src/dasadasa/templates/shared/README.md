# Shared Templates

این پوشه فقط اجزای عمومی و بدون وابستگی به Bounded Context خاص را نگه می‌دارد:
- components/: اجزای مستقل با قرارداد ورودی روشن.
- macros/: قطعات کوچک و پارامتریک.
- patterns/: ترکیب چند Component در الگوی صفحه.

Shared نباید Query، مجوزدهی، تراکنش یا منطق Domain اجرا کند. هر Component باید حالت‌های مرتبط، دسترس‌پذیری، RTL، Light/Dark و ورودی‌های خود را مستند کند.
