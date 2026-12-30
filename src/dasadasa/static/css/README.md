# CSS Architecture

CSS بومی و بدون Build Tool اجرا می‌شود. ساختار:
- tokens/: رنگ، فاصله، Typography، Border، Shadow و Z-index.
- themes/: مقادیر Light و Dark.
- base/: سند، تایپوگرافی، RTL و دسترس‌پذیری.
- components/: ظاهر اجزای مشترک.
- layouts/: ظاهر سطح‌های Public/Auth/Workspace/Admin/Focused.
- patterns/: الگوهای ترکیبی.
- modules/: ظاهر اختصاصی ماژول.
- entrypoints/: ترتیب بارگذاری هر محیط.

تمام کلاس‌های اختصاصی با `dasa-` شروع می‌شوند. برای جهت و فاصله از CSS Logical Properties استفاده کنید. از رنگ و فاصله ثابت در Componentها پرهیز و Token معنایی را مصرف کنید. Selector عمومی، وابستگی CSS بین ماژول‌ها و `!important` بدون دلیل ممنوع است.

ترتیب بارگذاری: Bootstrap RTL، Tokens، Themes، Base، Components، Layout، Pattern/Module. هر Entrypoint فقط منابع همان محیط را وارد می‌کند. Light/Dark، RTL، Focus، Keyboard و prefers-reduced-motion باید بررسی شوند.
