# معماری CSS

## فناوری
CSS بومی و قابل بارگذاری مستقیم مرورگر استفاده می‌شود. در مرحله Foundation هیچ Sass، PostCSS، Tailwind، Vite یا Bundler جدیدی اضافه نمی‌شود. Bootstrap RTL به‌عنوان Vendor جدا و با نسخه دقیق pin می‌شود.

## لایه‌ها
1. tokens/: رنگ، فاصله، تایپوگرافی، Border، Shadow و Z-index.
2. themes/: مقادیر Light و Dark برای توکن‌های معنایی.
3. base/: document، typography، RTL و accessibility.
4. components/: ظاهر اجزای مشترک.
5. layouts/: چیدمان محیط‌های اصلی.
6. patterns/: الگوهای ترکیبی.
7. modules/: ظاهر مختص یک حوزه.
8. entrypoints/: ترتیب بارگذاری هر محیط.

## ترتیب بارگذاری
Entrypoint پایه باید Tokenها و Theme را پیش از Component و Layout بارگذاری کند. Entrypoint هر محیط فقط CSS موردنیاز آن محیط را وارد می‌کند. در HTML، Bootstrap RTL باید پیش از CSS اختصاصی داسا بارگذاری شود تا Overrideهای کنترل‌شده ممکن باشند.

## Convention
تمام کلاس‌های اختصاصی با dasa- شروع می‌شوند. الگوی BEM برای اجزای پیچیده پیشنهاد می‌شود: dasa-sidebar__item--active.

از margin-left/right و padding-left/right در کد جدید استفاده نشود؛ ویژگی‌های Logical مانند margin-inline-start و padding-inline-end ترجیح دارند.

## محدودسازی دامنه
استایل ماژول نباید از Selector عمومی مانند button یا .card برای بازنویسی کل سامانه استفاده کند. از کلاس‌های Namespace و Scope صفحه استفاده شود. CSS ماژول فقط در Entrypoint صفحه‌های مرتبط بارگذاری می‌شود.

## Theme
قالب روی html مقدار data-bs-theme را تنظیم می‌کند. توکن‌های معنایی در themes/light.css و themes/dark.css تعریف می‌شوند. Componentها نباید Hex ثابت داشته باشند.

## Responsive
از Breakpointهای Bootstrap یا CSS Media Query هم‌راستا استفاده شود. عرض ثابت Sidebar/Context Panel در موبایل اعمال نشود. Split View در موبایل به جریان تک‌ستونه تبدیل شود.

## قواعد کیفیت
- از !important به‌عنوان راه‌حل پیش‌فرض استفاده نشود.
- Selectorهای بیش از حد تو در تو نوشته نشوند.
- انیمیشن به prefers-reduced-motion احترام بگذارد.
- Focus قابل مشاهده باشد.
- کنتراست Light و Dark جداگانه تست شود.
- فایل CSS هر Component فقط ظاهر همان Component را نگه دارد.
