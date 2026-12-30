# JavaScript Entrypoints

هر سطح رابط Entrypoint مستقل دارد. Public نباید JavaScript مدیریت یا آزمون را بارگذاری کند. Entrypoint فقط Core و Componentهای موردنیاز را import می‌کند؛ رفتار پیچیده صفحه در pages/ و رفتار دامنه در modules/ قرار می‌گیرد. تمام فایل‌ها ES Module هستند و از Global Variable استفاده نمی‌کنند.
