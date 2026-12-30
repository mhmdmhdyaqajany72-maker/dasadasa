# معماری رابط کاربری داسا

این سند قرارداد لایه Presentation را تعریف می‌کند. رابط داسا با FastAPI و Jinja2 به‌صورت Server-Side Rendering ارائه می‌شود. Bootstrap RTL چارچوب پایه است و توسعه اختصاصی با CSS و JavaScript بومی و ماژولار انجام می‌شود. در مرحله Foundation ابزار Build جدید اضافه نمی‌شود.

## سطوح رابط
1. Public: خانه، معرفی، اخبار، رویدادها، ویدئوهای کوتاه، کاتالوگ دوره و خلاصه عمومی پروژه.
2. Auth: ورود، ثبت‌نام، بازیابی و تغییر رمز.
3. Workspace: پروفایل، دوره‌های من، درخواست‌ها، اعلان‌ها، آزمون‌ها و مشارکت‌ها.
4. Admin: مدیریت محتوا، کاربران، سازمان‌ها، دوره‌ها، پروژه‌ها، فرم‌ها، حمایت، مسابقه، آزمون، مدرک و گزارش‌ها.
5. Focused: تجربه متمرکز برای شرکت در آزمون و مسابقه.

Public و پنل‌های داخلی از Design System مشترک استفاده می‌کنند، اما Layout و Navigation آن‌ها مستقل است.

## لایه‌های Presentation
- Route/Controller: دریافت درخواست HTTP و فراخوانی Use Case یا Query.
- View Model: آماده‌سازی داده مختص صفحه با نوع و ساختار روشن.
- UI Context: داده مشترک Layout مانند Theme، عنوان، Breadcrumb، Navigation و Context Panel.
- Jinja Template: تولید HTML بدون دسترسی به ORM یا منطق دامنه.
- CSS: توکن، Theme، Component، Layout، Pattern و استایل ماژول.
- JavaScript: تعامل مرورگر و بهبود تجربه کاربری؛ نه مرجع حقیقت کسب‌وکار.

جریان استاندارد: Browser → FastAPI Page Route → Application Query/Use Case → View Model + UI Context → Jinja2 → HTML.

## قرارداد Layout
`layouts/base.html` سند HTML، زبان فارسی، جهت RTL، Theme، منابع عمومی و Toast Container را فراهم می‌کند. Layoutهای فرزند عبارت‌اند از public، auth، workspace، admin و focused. Layout مدیریت از Layout فضای کاری ارث می‌برد، اما Navigation و Context Panel را برای محیط مدیریت تنظیم می‌کند.

## ساختار منابع
- `templates/shared/components`: Componentهای مستقل و قابل استفاده مجدد.
- `templates/shared/patterns`: الگوهای ترکیبی چند Component.
- `templates/modules/<module>`: صفحات متعلق به ماژول Backend متناظر.
- `templates/preview`: صفحه‌های نمایشی فقط برای local/test.
- `static/css`: توکن، Theme، Base، Component، Layout، Pattern، Module و Entrypoint.
- `static/js`: Core، Component، رفتار ماژول، Page و Entrypoint.
- `app/web/preview`: Fixture و Route نمایشی.

## تصمیم‌های بصری
- سبز اصلی: `#009B77`
- آجری تأکیدی: `#AA2704`
- متن مرجع: `#435350`
- سبز تیره Navigation: `#033635`
- فونت اصلی: Vazirmatn با Fallback مناسب
- Theme: Light و Dark با CSS Tokens و `data-bs-theme`
- RTL: ویژگی‌های Logical مانند `margin-inline` و `padding-inline`

رنگ آجری به‌تنهایی معنای خطا ندارد؛ رنگ‌های Success/Warning/Danger مستقل تعریف می‌شوند.

## اصول امنیت و کیفیت
- Autoescape قالب HTML فعال بماند.
- Markdown و HTML ذخیره‌شده پیش از نمایش Sanitization شوند.
- `safe` برای داده خام کاربر استفاده نشود.
- CSRF برای عملیات تغییردهنده الزامی است.
- پنهان‌کردن دکمه، کنترل دسترسی نیست.
- فایل خصوصی از Static عمومی ارائه نشود.
- Preview فقط داده ساختگی و محدود به local/test دارد.
- Timer، قیمت، ظرفیت و مجوز سمت مرورگر صرفاً نمایش‌اند؛ Backend مرجع نهایی است.
- صفحه‌ها باید حالت Loading، Empty، Error، Forbidden و Success متناسب داشته باشند.

## مستندات تکمیلی
- [برنامه فرانت‌اند](frontend-implementation-plan.md)
- [الگوی پنل مدیریت](admin-workspace.md)
- [داده‌های Preview](preview-data.md)
- [راهنمای طراحی](ui-guidelines.md)
- [سیستم Layout](layout-system.md)
- [توکن‌های طراحی](design-tokens.md)
- [کاتالوگ Componentها](component-catalog.md)
- [قرارداد Templateها](template-conventions.md)
- [معماری CSS](css-architecture.md)
- [معماری JavaScript](javascript-architecture.md)
- [RTL و تایپوگرافی](rtl-and-typography.md)
- [دسترس‌پذیری](accessibility.md)
- [مدیریت منابع](asset-management.md)
