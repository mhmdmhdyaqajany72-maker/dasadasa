# CSS Entrypoints

هر محیط یک فایل Entry Point دارد: base، public، auth، workspace، admin و focused. ترتیب ورودی باید Token، Theme و Base را پیش از Component و Layout بارگذاری کند. Entrypoint مدیریتی نباید در سایت عمومی بارگذاری شود. فعلاً از CSS @import بومی استفاده می‌شود و Build Tool جدیدی لازم نیست.
