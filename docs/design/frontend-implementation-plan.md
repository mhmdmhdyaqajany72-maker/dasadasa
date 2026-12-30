# برنامه پیاده‌سازی کامل فرانت‌اند

## ۱. هدف
هدف، تکمیل Presentation مستقل و قابل آزمایش پیش از پیاده‌سازی کامل Backend است. رابط با داده ساختگی معتبر آزمایش می‌شود و بعداً داده Preview با View Modelهای متصل به Application Queryهای واقعی جایگزین خواهد شد، بدون بازنویسی Template، CSS و JavaScript.

## ۲. اصول
1. Modular Monolith و مرزبندی فعلی Backend حفظ می‌شود.
2. هر صفحه متعلق به یک ماژول دامنه است.
3. UI هیچ‌گاه Repository، SQLAlchemy Model یا منطق Domain را فراخوانی نمی‌کند.
4. داده نمایشی از داده عملیاتی جداست.
5. هر سطح رابط Entrypoint CSS و JavaScript مستقل دارد.
6. Shared فقط برای اجزای بدون وابستگی دامنه استفاده می‌شود.
7. ابزار Build جدید در مرحله فعلی اضافه نمی‌شود.
8. JavaScript اختصاصی ماژول/صفحه فقط زمانی افزوده می‌شود که تعامل واقعی و قرارداد DOM آن صفحه مشخص شده باشد؛ فایل خالی یا تابع بی‌اثر به‌عنوان قابلیت تکمیل‌شده ایجاد نمی‌شود.

## ۳. Layoutها
| Layout | مصرف |
|---|---|
| layouts/base.html | سند پایه، زبان، RTL، Theme و منابع عمومی |
| layouts/public/base.html | سایت عمومی |
| layouts/auth/base.html | ورود و ثبت‌نام |
| layouts/workspace/base.html | فضای کاری عضو |
| layouts/admin/base.html | پنل مدیر و ناظر |
| layouts/focused/base.html | محیط متمرکز آزمون و مسابقه |

پنل مدیریت شامل Topbar سرتاسری، Sidebar سمت راست، Main Workspace مرکزی و Context Panel اختیاری سمت چپ است. در موبایل Sidebar به Drawer و Context Panel به Offcanvas تبدیل می‌شود.

## ۴. ساختار منابع
```text
src/dasadasa/
├── app/web/preview/{router.py,data/}
├── templates/
│   ├── layouts/
│   ├── shared/{components/,macros/,patterns/}
│   ├── modules/<module>/{public/,workspace/,admin/,focused/}
│   └── preview/
└── static/
    ├── css/{tokens/,themes/,base/,components/,layouts/,patterns/,modules/,entrypoints/}
    ├── js/{core/,components/,modules/,pages/,entrypoints/}
    ├── fonts/
    ├── icons/
    ├── images/
    └── vendor/
```

## ۵. قرارداد Template
هر صفحه از Layout مناسب ارث می‌برد. Route، View Model اختصاصی و `ui` را به قالب می‌دهد. مسیر Template نسبت به ریشه templates است؛ برای مثال `modules/projects/admin/list.html`. صفحه نباید HTML document یا Navigation سراسری را تکرار کند.

## ۶. تقسیم CSS
| لایه | محتوا |
|---|---|
| tokens/ | رنگ، فاصله، تایپوگرافی، Border، Shadow و Z-index |
| themes/ | مقادیر Light و Dark |
| base/ | Document، Typography، RTL و Accessibility |
| components/ | ظاهر Component مشترک |
| layouts/ | چیدمان سطوح اصلی |
| patterns/ | Dashboard، Split View، Table و Form Page |
| modules/ | ظاهر مختص دامنه |
| entrypoints/ | ترتیب بارگذاری هر محیط |

ترتیب بارگذاری: Vendor → Tokens → Theme → Base → Component → Layout → Pattern/Module. کلاس اختصاصی با `dasa-` شروع می‌شود و ویژگی‌های Logical برای RTL ترجیح دارند.

## ۷. تقسیم JavaScript
| لایه | مسئولیت |
|---|---|
| core/ | DOM، HTTP، CSRF، Theme، فرم و آپلود |
| components/ | Sidebar، Context Panel، Toast، Modal و Table |
| modules/ | رفتار مشترک یک دامنه، در صورت وجود تعامل مختص دامنه |
| pages/ | هماهنگی رفتار یک صفحه |
| entrypoints/ | واردکردن منابع لازم هر محیط |

از ES Modules استفاده می‌شود؛ Global Variable و دست‌کاری innerHTML با داده کاربر ممنوع است. Bootstrap مرجع Modal، Dropdown و Offcanvas باقی می‌ماند.

## ۸. داده نمایشی
Fixtureها در `app/web/preview/data` قرار می‌گیرند. داده باید ساختگی، deterministic و مستقل از DB/Redis/API باشد. Routeهای Preview فقط در local/test ثبت می‌شوند، در OpenAPI دیده نمی‌شوند و در Production نباید موجود باشند.

## ۹. گردش ساخت صفحه
1. نیازمندی و مالکیت ماژول مشخص شود.
2. سناریو و Acceptance Criteria ثبت شود.
3. Route و قرارداد View Model تعریف شود.
4. Template با Layout مناسب ساخته شود.
5. Componentهای مشترک استفاده شوند.
6. CSS اختصاصی در Namespace ماژول اضافه شود.
7. JavaScript فقط برای تعامل لازم اضافه شود.
8. Fixture موفق، خالی، خطا و عدم مجوز فراهم شود.
9. Template Compile، Autoescape، RTL، Responsive و Keyboard تست شود.
10. با آماده‌شدن Backend، Fixture با Application Query جایگزین شود.

## ۱۰. معیار پذیرش
- تمام Templateها Compile شوند.
- Template به ORM/Repository وابسته نباشد.
- فرم‌ها Label، خطا و وضعیت ارسال داشته باشند.
- جدول‌ها Empty و No-Results را تفکیک کنند.
- Sidebar و Context Panel در موبایل قابل استفاده باشند.
- Light/Dark و RTL تست شوند.
- فایل خصوصی در Static عمومی نباشد.
- منطق امنیتی/تجاری فقط در JavaScript اعمال نشود.
- Preview در Production ثبت نشود.
- منابع نامرتبط در صفحه بارگذاری نشوند.

## ۱۱. خارج از محدوده
درگاه واقعی، ایمیل/SMS، بارگذاری فایل عملیاتی، احراز هویت Production، مجوزدهی واقعی، محاسبه نهایی امتیاز، صدور واقعی مدرک و عملیات DB بخشی از Preview نیستند.
