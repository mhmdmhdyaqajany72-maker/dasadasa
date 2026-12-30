# قراردادهای لایه Presentation

## مسئولیت
Presentation درخواست HTTP را به فرمان یا Query لایه Application تبدیل می‌کند و نتیجه را با View Model برای Jinja آماده می‌سازد. Presentation مالک منطق تجاری یا داده پایدار نیست.

## Page Route
- مسیر و روش HTTP را تعریف می‌کند.
- ورودی را از Path، Query، Form یا Session می‌گیرد.
- هویت، CSRF و مجوز را از سازوکار معتبر Backend می‌گیرد.
- Application Use Case یا Query را فراخوانی می‌کند.
- پاسخ HTML یا Redirect استاندارد تولید می‌کند.

## View Model
- فقط داده لازم برای نمایش صفحه را دارد.
- از نوع‌های ساده، Enum نمایشی و ساختار قابل پیش‌بینی استفاده می‌کند.
- ORM Model، Repository، Session دیتابیس یا Secret را افشا نمی‌کند.
- داده حساس را فقط پس از مجوز صریح وارد می‌کند.

## UI Context
تابع `build_ui_context` داده مشترک Layout شامل surface، theme، page_title، navigation، breadcrumb، action و context_panel را تولید می‌کند. این تابع نباید به دیتابیس متصل شود یا مجوزدهی را جایگزین کند.

## Jinja و Static
قالب‌ها HTML را تولید می‌کنند؛ Query، تراکنش، منطق دامنه و فراخوانی سرویس در Jinja ممنوع است. Autoescape باید فعال بماند. مسیر /static فقط Asset عمومی را ارائه می‌کند؛ فایل خصوصی از Files Module و پس از کنترل مجوز تحویل می‌شود.

## خطا و بازخورد
خطای ورودی به فرم با حفظ داده معتبر بازگردد. عدم مجوز با پاسخ مناسب نمایش یابد. خطای داخلی نباید Stack Trace یا Secret افشا کند. عملیات نوشتن دارای CSRF و پیام نتیجه قابل فهم است.

## Preview
Routeهای Preview از همان Jinja/Layout و UI Context استفاده می‌کنند، اما منبع داده ساختگی است. فقط در local/test ثبت می‌شوند و در OpenAPI عمومی ظاهر نمی‌شوند.
