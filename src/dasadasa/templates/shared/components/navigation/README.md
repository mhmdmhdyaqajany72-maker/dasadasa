# Navigation Components

این پوشه Brand، Breadcrumbs، Public Header، Sidebar، Topbar و Context Panel را نگه می‌دارد. منو و اطلاعات صفحه از UI Context به قالب داده می‌شوند.

Sidebar در Desktop بخشی از Layout است و در Mobile به Drawer تبدیل می‌شود. Context Panel در Desktop به‌صورت ستون اختیاری است و در Mobile به Offcanvas تبدیل می‌شود. در صفحه‌های Admin، Topbar تمام‌عرض، Sidebar سمت راست، Main Workspace مرکز و Context Panel سمت چپ قرار می‌گیرند.

قواعد:
- عنصر مقصد با href و دکمه عملیاتی با button ساخته شود.
- مقصد فعال aria-current=page داشته باشد.
- Icon-only Button باید aria-label داشته باشد.
- Sidebar و Context Panel در موبایل با Escape بسته می‌شوند، Focus را مدیریت می‌کنند و اسکرول بدنه را متوقف می‌کنند.
- وجود لینک در Sidebar به معنی مجوز دسترسی نیست؛ Backend باید دسترسی را بررسی کند.
