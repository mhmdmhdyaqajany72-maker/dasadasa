# Accessibility and RTL Contract

## Language and direction
صفحه فارسی با `lang=fa` و `dir=rtl` شروع می‌شود. برای شناسه، URL، ایمیل، شماره، کد و متن فنی از `dir=ltr` یا `unicode-bidi:isolate` استفاده شود.

## Labels and groups
- هر کنترل فرم Label واقعی متصل با for/id دارد.
- Placeholder به‌تنهایی Label نیست.
- مجموعه Radio/Checkbox داخل Fieldset و Legend است.
- help و error با aria-describedby متصل می‌شوند.
- خطا با aria-invalid مشخص می‌شود.

## Navigation
- Navigation با nav و نام قابل دسترس مشخص می‌شود.
- مورد فعال aria-current=page دارد.
- Icon Button نام قابل دسترس دارد.
- لینک برای Navigation و Button برای Action استفاده می‌شود.
- منوهای Dropdown عمومی به‌صورت منوی دسترس‌پذیر عادی لینک/دکمه‌اند، نه role=menu ناقص.

## Overlays
- Modal عنوان با aria-labelledby دارد و توضیح اختیاری با aria-describedby.
- Tooltip برای اطلاعات غیرضروری است؛ توضیح لازم باید همیشه قابل مشاهده باشد.
- Drawer در موبایل Focus trap، Escape، focus restore و background scroll lock دارد.
- Sidebar و Context Panel هم‌زمان باز نمی‌مانند.

## Status and feedback
- Success/Warning/Danger/Info از متن و رنگ استفاده می‌کنند.
- Toast برای پیام زودگذر؛ خطای فرم باید تا اصلاح باقی بماند.
- Skeleton با aria-hidden و پیام Screen Reader همراه است.
- Loading control باید aria-busy یا متن دسترس‌پذیر داشته باشد.

## Motion and contrast
- Focus indicator نباید حذف شود.
- prefers-reduced-motion رعایت شود.
- متن و کنترل‌ها باید کنتراست قابل قبول داشته باشند؛ رنگ برند به‌تنهایی معیار نیست.
- Disabled را با opacity تنها نشان ندهید؛ state واقعی disabled/aria-disabled استفاده شود.

## RTL implementation
از margin-inline، padding-inline، border-inline، inset-inline-start/end و logical radius استفاده کنید. جهت آیکون‌های معنایی مثل Back/Forward باید براساس جهت رابط بازبینی شود؛ آیکون‌های برند یا فایل نباید بی‌دلیل mirror شوند.
