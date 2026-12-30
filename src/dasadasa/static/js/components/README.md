# JavaScript Components

رفتار اجزای تعاملی مشترک در این مسیر قرار می‌گیرد. تمام فایل‌ها ES Modules هستند.

- sidebar.js: Drawer واکنش‌گرا، Focus Trap، Escape، focus restore و هماهنگی با Context Panel.
- context-panel.js: پنل زمینه‌ای دسکتاپ قابل جمع‌شدن و Offcanvas موبایل.
- toast.js: نمایش Toast امن با textContent، timeout و dismiss.
- tooltips.js: راه‌اندازی Bootstrap Tooltip و Popover.
- form-controls.js: Password Toggle، Character Counter و Dismissible Alert.
- file-upload.js: نمایش نام فایل و اعتبارسنجی UX نوع/حجم انتخابی.
- filters.js: فیلتر محلی اقلام موجود در DOM.
- data-table.js: marker اولیه جدول؛ sort/page واقعی سمت سرور است.
- design-system-showcase.js: تعامل‌های نمونه صفحه Showcase.

هیچ منطق امنیتی یا تجاری در این فایل‌ها قرار نمی‌گیرد. داده پویا با textContent نمایش داده شود. initializerها باید قابل اجرای مجدد باشند و Event Listener تکراری نسازند.
