# سیستم Layout و ارث‌بری قالب‌ها

## سلسله‌مراتب
layouts/base.html ریشه سند است. Layoutهای public، auth، workspace، admin و focused از آن ارث می‌برند. admin/base.html از workspace/base.html ارث می‌برد تا قراردادهای پوسته و Blockهای آن را استفاده کند، اما Block بدنه را برای چیدمان مدیریتی تمام‌عرض بازتعریف می‌کند.

## مسئولیت Layoutها
- **base:** HTML document، lang، dir، Theme، meta، CSS پایه و Blockهای عمومی.
- **public:** Header عمومی، Navigation وب‌سایت، محتوای مرکزی و Footer.
- **auth:** پوسته کم‌حواس‌پرتی برای ورود و ثبت‌نام.
- **workspace:** فضای کاری کاربر، Navigation کاربری و Main Content.
- **admin:** نوار بالایی تمام‌عرض، Sidebar سمت راست، Main Workspace مرکزی و Context Panel شرطی سمت چپ.
- **focused:** محیط متمرکز آزمون و مسابقه، بدون منوی غیرضروری.

## Blockهای توصیه‌شده
title، meta، styles، body_class، body، sidebar، topbar، page_header، main_content، context_panel، footer و scripts. نام و ترتیب Blockها قرارداد داخلی‌اند و تغییر آن‌ها باید با بررسی صفحات فرزند انجام شود.

## Admin Shell
Admin از Workspace به‌عنوان پایه ارث‌بری استفاده می‌کند، اما ساختار Grid مستقل دارد:
- ردیف اول: Topbar با عرض کل viewport.
- ردیف دوم، ستون راست: Sidebar.
- ردیف دوم، ستون مرکزی: Main Workspace.
- ردیف دوم، ستون چپ: Context Panel اختیاری.

در نبود Context Panel، Main Workspace فضای آزاد را دریافت می‌کند. در موبایل Sidebar به Drawer و Context Panel به Offcanvas تبدیل می‌شود.

## Context Panel
Context Panel پیش‌فرض پنهان است. View Model صفحه یا UI Context می‌تواند `ui.context_panel.visible` را فعال کند. اگر پنل فعال نیست، ستون آن حذف می‌شود و Main Workspace تمام فضای باقی‌مانده را می‌گیرد. در موبایل محتوا در Offcanvas استفاده می‌شود و نباید نسخه تکراری از همان داده ایجاد شود.

## Split View
Split View یک Pattern است، نه Layout پایه. فقط در صفحاتی مانند فهرست/جزئیات که انتخاب یک ردیف و مشاهده جزئیات هم‌زمان مفید است استفاده شود. در موبایل باید به فهرست و صفحه جزئیات متوالی تبدیل شود.

## مسیر URL
نام فایل Template به URL وابسته نیست. Route ماژول تعیین می‌کند کدام Template Render شود. تغییر URL نباید به تغییر بی‌دلیل ساختار فایل HTML منجر شود.
