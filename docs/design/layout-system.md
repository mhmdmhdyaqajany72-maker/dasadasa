# سیستم Layout و ارث‌بری قالب‌ها

## سلسله‌مراتب
layouts/base.html ریشه سند است. Layoutهای public، auth، workspace، admin و focused از آن ارث می‌برند. admin/base.html از workspace/base.html ارث می‌برد، چون ساختار پوسته کاری مشابه است؛ Navigation و Context Panel در Blockهای قابل جایگزینی باقی می‌مانند.

## مسئولیت Layoutها
- **base:** HTML document، lang، dir، Theme، meta، CSS پایه و Blockهای عمومی.
- **public:** Header عمومی، Navigation وب‌سایت، محتوای مرکزی و Footer.
- **auth:** پوسته کم‌حواس‌پرتی برای ورود و ثبت‌نام.
- **workspace:** فضای کاری کاربر، Navigation کاربری و Main Content.
- **admin:** پوسته مدیریتی، Sidebar، Topbar، Main Workspace و Context Panel شرطی.
- **focused:** محیط متمرکز آزمون و مسابقه، بدون منوی غیرضروری.

## Blockهای توصیه‌شده
title، meta، styles، body_class، body، sidebar، topbar، page_header، main_content، context_panel، footer و scripts.

نام و ترتیب Blockها قرارداد داخلی‌اند و تغییر آن‌ها باید با بررسی صفحات فرزند انجام شوند.

## Context Panel
Context Panel پیش‌فرض پنهان است. View Model صفحه یا UI Context می‌تواند ui.context_panel.visible را فعال کند. اگر پنل فعال نیست، Main Workspace تمام عرض موجود را می‌گیرد. در موبایل محتوا در Offcanvas استفاده می‌شود و نباید نسخه تکراری از همان داده ایجاد شود.

## Split View
Split View یک Pattern است، نه Layout پایه. فقط در صفحاتی مانند فهرست/جزئیات که انتخاب یک ردیف و مشاهده جزئیات هم‌زمان مفید است استفاده شود. در موبایل باید به فهرست و صفحه جزئیات متوالی تبدیل شود.

## مسیر URL
نام فایل Template به URL وابسته نیست. Route ماژول تعیین می‌کند کدام Template Render شود. تغییر URL نباید به تغییر بی‌دلیل ساختار فایل HTML منجر شود.
