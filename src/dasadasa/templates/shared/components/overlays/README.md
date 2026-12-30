# Overlay Components

این پوشه نمونه‌های Template برای Modal، Dropdown، Tooltip و Popover را نگه می‌دارد. APIهای ترکیبی و Caller-based در `shared/macros/overlays.html` هستند.

Bootstrap 5.3.9 رفتار Modal، Dropdown، Tabs، Tooltip، Popover و Offcanvas را مدیریت می‌کند. کامپوننت اختصاصی فقط ظاهر، Attributeهای سازگار و محتوا را آماده می‌کند. از تعریف نقش menu برای هر Dropdown عمومی خودداری کنید؛ منوی حاوی فرم یا لینک‌های معمولی لزوماً ARIA Menu نیست.

Modal دارای عنوان و در صورت وجود توضیح، aria-labelledby و aria-describedby است. Trigger باید data-bs-toggle و data-bs-target مشخص داشته باشد. Tooltip باید از طریق data-bs-toggle=tooltip و متن ساده title فعال شود. Popover برای محتوای پیچیده یا HTML خام استفاده نشود.
