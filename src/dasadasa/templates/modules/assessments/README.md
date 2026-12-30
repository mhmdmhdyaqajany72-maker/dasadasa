# Templates ماژول assessments

کاتالوگ، طراحی آزمون، بانک سؤال، تلاش، پاسخ، نتیجه و ارزیابی.

صفحات فقط در صورت وجود Use Case و Route واقعی ایجاد شوند. مسیرهای پیشنهادی بر حسب نیاز شامل public/، workspace/ و admin/ هستند. هر صفحه از Layout مناسب ارث می‌برد، View Model صریح دریافت می‌کند و از Shared Components استفاده می‌کند. منطق دامنه، Query پایگاه داده و مجوزدهی در Template قرار نمی‌گیرد. CSS و JavaScript اختصاصی در Namespace همین ماژول نگهداری و فقط در Entry Point صفحه/محیط مرتبط بارگذاری می‌شوند.
