# Templates — راهنمای کامل Jinja2

## مسئولیت
این مسیر تمام HTMLهای Server-Side Rendered را نگه می‌دارد. قالب فقط Presentation است؛ Query پایگاه داده، منطق Domain، مجوزدهی، تراکنش و فراخوانی سرویس خارجی در Jinja ممنوع است.

## ساختار
- layouts/: پوسته‌های عمومی، احراز هویت، Workspace، مدیریت و محیط متمرکز.
- shared/macros/: قطعات کوچک پارامتریک.
- shared/components/: اجزای مستقل و قابل استفاده مجدد.
- shared/patterns/: ترکیب چند Component در الگوی صفحه.
- modules/: صفحات متعلق به هر Bounded Context.
- errors/: صفحات خطای HTML.
- emails/: قالب‌های مستقل ایمیل.

## وراثت Layout
هر صفحه از Layout مناسب ارث می‌برد. layouts/base.html سند HTML، زبان، جهت، Theme و منابع عمومی را تعریف می‌کند. Layoutهای فرزند فقط ساختار محیط و Blockهای لازم را مشخص می‌کنند. Public و Admin از Design System مشترک، ولی از Navigation و Layout مستقل استفاده می‌کنند.

## قرارداد داده
هر صفحه request و ui را دریافت می‌کند. ui داده‌های پوسته مانند surface، theme، page_title، breadcrumbs، sidebar_groups و context_panel را نگه می‌دارد. داده اختصاصی صفحه در View Model مستقل و با نام page یا نام صریح‌تر ارسال می‌شود. View Model در Presentation ماژول ساخته می‌شود؛ Template به Repository یا ORM دسترسی ندارد.

## Shared
Macro برای قطعات کوچک و بدون چرخه عمر، Component برای جزء مستقل و Pattern برای ترکیب چند Component است. اجزای دارای منطق تجاری یا وابستگی به یک حوزه نباید در Shared قرار گیرند.

## Modules
هر پوشه با نام ماژول Backend متناظر است. صفحات در صورت نیاز در public، workspace و admin تفکیک می‌شوند. Template یک ماژول نباید Template خصوصی ماژول دیگر را Include کند.

## امنیت
Autoescape برای HTML فعال است. از safe روی داده خام کاربر استفاده نکنید. Markdown قبل از نمایش باید پاک‌سازی شود. فایل خصوصی از Static عمومی سرو نمی‌شود. CSRF برای عملیات تغییردهنده الزامی است. مخفی کردن دکمه جایگزین مجوزدهی در Backend نیست.

## نام‌گذاری
فایل‌ها snake_case.html هستند؛ مسیر Template نسبت به ریشه این پوشه نوشته می‌شود، مانند modules/projects/admin/list.html. نام‌های list، detail، create، edit و review برای کاربردهای متداول توصیه می‌شوند.

## افزودن صفحه
مالک دامنه و Route را مشخص کنید؛ View Model را در Presentation بسازید؛ Layout مناسب را انتخاب کنید؛ از Shared استفاده کنید؛ CSS/JS را فقط در صورت نیاز و در Namespace ماژول اضافه کنید؛ حالت‌های موفق، خطا، خالی، Loading و عدم مجوز را پوشش دهید؛ تست Render و Escape بنویسید.

## تست
تمام Templateها باید Compile شوند. صفحات حساس با Request و View Model معتبر Render شوند. Autoescape، ارث‌بری Layout، Context Panel اختیاری، مسیر Static و حالت‌های Empty/Error تست شوند. جزئیات در docs/design/ قرار دارد.
