# Templates — راهنمای Jinja2

## مسئولیت
این مسیر HTMLهای Server-Side Rendered را نگه می‌دارد. Template فقط Presentation است و نباید به ORM، Repository، دیتابیس، سرویس خارجی یا منطق Domain دسترسی داشته باشد.

## ساختار
- layouts/: پوسته Public، Auth، Workspace، Admin و Focused.
- shared/components/: اجزای مستقل و عمومی.
- shared/macros/: قطعات کوچک پارامتریک.
- shared/patterns/: ترکیب چند Component در الگوهای پرتکرار.
- modules/: صفحات ماژول دامنه متناظر.
- preview/: صفحات فقط نمایشی local/test.
- errors/: صفحات خطای HTTP.
- emails/: قالب ایمیل.

## قرارداد داده
هر صفحه `request`، `ui` و View Model مختص صفحه را دریافت می‌کند. `ui` برای Theme، surface، عنوان، Breadcrumb و Navigation است؛ `page` یا نام صریح دیگر برای داده همان صفحه. View Model در Presentation ساخته می‌شود.

## انتخاب Layout
- Public: محتوای قابل مشاهده عمومی.
- Auth: احراز هویت.
- Workspace: کاربر ثبت‌نام‌شده.
- Admin: مدیر و ناظر مجاز.
- Focused: آزمون و مسابقه.

## نام‌گذاری
فایل snake_case.html است. نام Template نسبت به ریشه این مسیر نوشته می‌شود؛ مانند `modules/projects/admin/list.html`. نام رایج صفحه‌ها list، detail، form، create، edit و review است.

## امنیت
Autoescape فعال بماند. روی داده خام کاربر از `safe` استفاده نشود. Markdown قبل از نمایش پاک‌سازی شود. فایل خصوصی URL عمومی ندارد. CSRF برای عملیات تغییردهنده الزامی است. نمایش ندادن دکمه جایگزین مجوزدهی نیست.

## Component و Pattern
Macro برای قطعات کوچک، Component برای جزء مستقل و Pattern برای ترکیب چند Component است. Shared نباید وابسته به ماژول تجاری خاص شود. ورودی Componentها باید روشن و مستند باشد.

## تست
تمام Templateها Compile شوند. صفحات اصلی با View Model نمونه Render شوند. Autoescape، RTL، Layout inheritance، حالت‌های Empty/Error/Forbidden و Context Panel اختیاری بررسی شوند.
