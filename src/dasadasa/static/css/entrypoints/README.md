# CSS Entrypoints

هر محیط فقط یک Entrypoint اصلی دارد: base، public، auth، workspace، admin و focused. Entrypoint ترتیب واردکردن لایه‌های CSS را تعیین می‌کند و نباید فایل‌های اختصاصی محیط دیگر را بارگذاری کند. Base باید قبل از صفحه و Layout بارگذاری شود. وابستگی‌ها را از طریق importهای نسبی و صریح نگه دارید.
