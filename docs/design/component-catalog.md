# کاتالوگ کامپوننت‌های مشترک

## قرارداد عمومی
هر کامپوننت باید هدف، ورودی، خروجی، حالت‌ها، الزامات دسترس‌پذیری و وابستگی‌هایش را مستند کند. کامپوننت مشترک نباید به ماژول دامنه خاص وابسته باشد.

## Navigation
| Component | مسئولیت |
|---|---|
| Brand | نمایش نشان و نام داسا |
| Sidebar | Navigation اصلی یک محیط |
| Sidebar Group | دسته‌بندی گزینه‌های Navigation |
| Sidebar Item | یک مقصد Navigation و حالت فعال |
| Topbar | عنوان کوتاه صفحه، Breadcrumb و ابزارهای عمومی |
| Breadcrumbs | نمایش مسیر سلسله‌مراتبی |
| Context Panel | محتوای جانبی مشروط به نیاز صفحه |
| User Menu | عملیات حساب کاربر |
| Mobile Drawer | نمایش Navigation در فضای محدود |

Sidebar داده آماده‌شده از Backend دریافت می‌کند. مجوزها در Backend بررسی می‌شوند؛ وجود یا نبود آیتم منو مرز امنیتی نیست.

## Actions
Button، Icon Button و Action Menu باید نوع، Variant، Size، Disabled و Loading مشخص داشته باشند. Icon Button همیشه Accessible Label دارد.

## Feedback
Alert، Toast، Empty State، Loading، Skeleton و Confirm Dialog حالت‌های مختلف بازخورد را پوشش می‌دهند. پیام‌ها باید متن قابل فهم داشته باشند و برای وضعیت مهم تنها به رنگ متکی نباشند.

## Data Display
Avatar، Status Badge، Metric Card، Data Table، File Attachment، Image Gallery و Timeline برای نمایش داده استفاده می‌شوند. این کامپوننت‌ها داده را تغییر نمی‌دهند و مجوز فایل را صادر نمی‌کنند.

## Forms
Form Field، Search Input، Filter Bar، File Upload و Markdown Editor قرارداد ورودی مشخص دارند. اعتبارسنجی اصلی در Backend تکرار می‌شود.

## Overlays
Modal، Offcanvas و Dropdown از Bootstrap استفاده می‌کنند. JavaScript اختصاصی فقط راه‌اندازی و هماهنگی رفتار پروژه را انجام می‌دهد؛ نسخه دوم از همان رفتار Bootstrap ساخته نمی‌شود.

## الگوی نام‌گذاری
- Template: نام مفهومی و snake_case.
- CSS: پیشوند dasa- و نام‌گذاری BEM.
- JS: ES Module با نام kebab-case.
- Attribute تعاملی: data-dasa-*.
- Attribute دسترس‌پذیری: استانداردهای aria-*.

## معیار پذیرش یک Component
1. مسئولیت واحد داشته باشد.
2. ورودی‌های مستند و قابل پیش‌بینی داشته باشد.
3. حالت Empty، Disabled، Error یا Loading مرتبط را پوشش دهد.
4. با Keyboard قابل استفاده باشد.
5. در Light و Dark قابل خواندن باشد.
6. در RTL و عرض موبایل درست عمل کند.
7. بدون دسترسی به Repository یا Domain کار کند.
8. در تست Template یا Browser قابل بررسی باشد.
