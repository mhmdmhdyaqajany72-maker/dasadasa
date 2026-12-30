# معماری رابط کاربری داسا

این سند قرارداد لایه Presentation را تعریف می‌کند. رابط داسا با FastAPI و Jinja2 به‌صورت Server-Side Rendering ارائه می‌شود. Bootstrap RTL چارچوب پایه است و توسعه اختصاصی با CSS و JavaScript بومی و ماژولار انجام می‌شود.

## سطوح رابط
1. Public: خانه، معرفی، اخبار، رویدادها، ویدئوهای کوتاه و کاتالوگ دوره.
2. Auth: ورود، ثبت‌نام، بازیابی و تغییر رمز.
3. Workspace: پروفایل، دوره‌های من، درخواست‌ها، اعلان‌ها و مشارکت‌ها.
4. Admin: مدیریت محتوا، کاربران، سازمان‌ها، دوره‌ها، پروژه‌ها، فرم‌ها، حمایت، مسابقه، آزمون و مدرک.
5. Focused: تجربه متمرکز آزمون و مسابقه.

## قرارداد Presentation
جریان استاندارد: Browser → FastAPI Page Route → Application Query/Use Case → View Model + UI Context → Jinja2 → HTML.

Route مالک درخواست است؛ View Model فقط داده موردنیاز صفحه را دارد؛ Jinja فقط HTML می‌سازد. Template به ORM، Repository یا منطق Domain دسترسی ندارد.

## Design System
هسته طراحی در [design-system/](design-system/README.md) تعریف شده است:
- [Foundation Tokens](design-system/foundations.md)
- [فهرست کامپوننت‌ها](design-system/component-inventory.md)
- [قرارداد API و Stateها](design-system/component-contracts.md)
- [راهنمای پیاده‌سازی](design-system/implementation-guidelines.md)
- [دسترس‌پذیری و RTL](design-system/accessibility-and-rtl.md)

Showcase در `/_preview/design-system` فقط در local/test در دسترس است و از Macroهای واقعی استفاده می‌کند.

## Layoutها
- layouts/base.html: سند HTML، lang/fa، dir/rtl، Theme و منابع عمومی.
- layouts/public/base.html: پوسته سایت عمومی.
- layouts/auth/base.html: ورود و ثبت‌نام.
- layouts/workspace/base.html: فضای کاری عضو.
- layouts/admin/base.html: Topbar سرتاسری، Sidebar راست، Workspace مرکز و Context Panel چپ اختیاری.
- layouts/focused/base.html: آزمون و مسابقه.

## فناوری
- Jinja2 و Bootstrap RTL 5.3.9
- CSS Variables، CSS Logical Properties و CSS بومی
- JavaScript ES Modules بومی
- Fixtureهای deterministic برای local/test
- عدم افزودن Build Tool فرانت‌اند در این مرحله

## اصول
- Autoescape فعال بماند.
- CSRF برای عملیات تغییردهنده الزامی است.
- مخفی‌کردن دکمه، کنترل دسترسی نیست.
- فایل خصوصی از Static عمومی ارائه نشود.
- Preview فقط داده ساختگی دارد.
- منطق تجاری، اعتبارسنجی امنیتی، مجوز و وضعیت واقعی از Backend تأمین می‌شود.
