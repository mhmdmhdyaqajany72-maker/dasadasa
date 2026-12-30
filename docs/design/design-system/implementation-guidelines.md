# Implementation Guidelines

## Layering
1. Tokens و Theme.
2. Base/RTL/Accessibility.
3. CSS Components.
4. Jinja Macros و Wrappers.
5. JavaScript progressive enhancement.
6. Page Patternها.
7. Module-specific widgets.

## Jinja
- Autoescape باید روشن بماند.
- هیچ ورودی کاربر با `safe` چاپ نشود.
- Macroها ورودی‌های صریح و مقدار پیش‌فرض ایمن دارند.
- Template به ORM، Repository یا Use Case دسترسی ندارد.
- برای IDهای دارای چند Instance، ID یکتا تولید شود.
- هرگز attribute HTML از رشته ورودی کاربر بدون allowlist ساخته نشود.

## CSS
- CSS بومی؛ بدون Sass، Tailwind یا Bundler در این مرحله.
- از Tokenهای Semantic استفاده شود، نه Hex مستقیم.
- از Logical Properties برای RTL استفاده شود.
- کلاس اختصاصی پیشوند `dasa-` دارد.
- هر Component مستقل و بدون selectorهای سراسری گسترده است.
- Focus ring و reduced motion حفظ شوند.
- CSS Vendor تغییر نمی‌کند؛ override داسا در static/css می‌ماند.

## JavaScript
- ES Modules بومی.
- رفتارهای Bootstrap دوباره نوشته نمی‌شوند.
- از `textContent` برای متن پویا استفاده شود؛ HTML پویا از ورودی کاربر ساخته نشود.
- JS فقط UX و Progressive Enhancement است؛ امنیت و validation نهایی در Backend انجام می‌شوند.
- Eventهای عمومی فقط در صورت نیاز تعریف شوند و نام آن‌ها با `dasa:` شروع شود.
- component initializer باید idempotent باشد تا بارگذاری مجدد/fragment navigation رفتار دوگانه نسازد.

## Accessibility
- هر Input دارای Label.
- Help/Error با aria-describedby وصل شوند.
- required با Attribute واقعی required اعمال شود و ستاره فقط نشانه بصری است.
- focus-visible قابل مشاهده باشد.
- Icon-only Button accessible name داشته باشد.
- Drawer در موبایل Focus را مدیریت، Escape را پشتیبانی و اسکرول بدنه را قفل کند.
- Toast پیام کوتاه و غیرمسدودکننده است؛ Alert خطای مهم باید پایدار بماند.
- وضعیت‌ها فقط با رنگ منتقل نشوند؛ متن یا نماد هم داشته باشند.

## Responsive
- Desktop Admin: Topbar تمام‌عرض، Sidebar راست، Main مرکز، Context Panel چپ.
- Tablet/Mobile: Sidebar Drawer و Context Panel Offcanvas.
- Form grid در عرض کوچک تک‌ستونه می‌شود.
- جدول در wrapper با scroll افقی قابل کنترل قرار می‌گیرد.
- هیچ کنترل اصلی نباید فقط با hover قابل دسترسی باشد.

## Security
- Frontend access gate نیست.
- CSRF token در هر عملیات تغییردهنده الزامی است.
- File accept و max_bytes تنها hint سمت کاربرند؛ MIME واقعی، محتوا، حجم، ویروس‌اسکن و مجوز در Backend کنترل می‌شوند.
- اطلاعات خصوصی نباید در View Model عمومی یا Static directory قرار گیرد.
- Toast و Tooltip نباید secret، token یا داده حساس نمایش دهند.

## Testing
- Template compile برای تمام HTMLها.
- Autoescape.
- Render Macroهای اصلی در حالت عادی و خطا.
- CSS/JS relative import existence.
- Preview route only local/test and excluded from OpenAPI.
- Browser QA روی Desktop، Tablet و Mobile در هر دو Theme.
