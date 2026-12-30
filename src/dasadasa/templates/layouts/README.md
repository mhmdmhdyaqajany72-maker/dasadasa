# Layouts

پوسته‌های مادر صفحات در این پوشه قرار می‌گیرند. هر Layout از base.html ارث می‌برد.

| Layout | کاربرد |
|---|---|
| base.html | HTML document، meta، زبان، جهت، Theme و منابع پایه |
| public/base.html | وب‌سایت عمومی، Navigation عمومی و Footer |
| auth/base.html | ورود، ثبت‌نام و بازیابی حساب |
| workspace/base.html | محیط کاری کاربر واردشده |
| admin/base.html | پوسته مدیریتی، Sidebar، Topbar و Context Panel شرطی |
| focused/base.html | آزمون و مسابقه بدون Navigation زائد |

Public و Admin از Design System مشترک استفاده می‌کنند، اما Navigation و ساختار مستقل دارند. Layout فقط پوسته است؛ داده و مجوز را از Backend دریافت می‌کند. Query، بررسی نقش و تغییر وضعیت موجودیت در Layout ممنوع است. تغییر نام Blockها یک تغییر قراردادی است و باید صفحات فرزند و تست‌ها بررسی شوند.
