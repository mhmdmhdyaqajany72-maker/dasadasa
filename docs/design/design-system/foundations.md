# Foundation Tokens

## رنگ برند
مقادیر برند ثابت‌اند:
- Brand Primary: `#009B77`
- Brand Accent: `#AA2704`
- Navigation Dark: `#033635`
- Text Reference: `#435350`

رنگ Accent برای تأکید بصری، مانند نوار بالایی Admin، استفاده می‌شود و به معنی خطا نیست. رنگ‌های Success، Warning، Danger و Info مستقل و معنایی‌اند.

## Semantic Tokens
کامپوننت نباید Hex رنگ را مستقیم تعریف کند. از توکن‌هایی مانند این موارد استفاده کنید:
- `--dasa-color-page`
- `--dasa-color-surface`
- `--dasa-color-surface-subtle`
- `--dasa-color-text`
- `--dasa-color-text-strong`
- `--dasa-color-text-muted`
- `--dasa-color-border`
- `--dasa-color-primary`
- `--dasa-color-danger`
- `--dasa-color-success-bg`

Light و Dark تمام توکن‌های معنایی را تعریف می‌کنند. تغییر Theme با `data-bs-theme` روی عنصر html انجام می‌شود.

## Typography
- خانواده اصلی: Vazirmatn.
- Fallback: Tahoma، Arial و sans-serif.
- مقیاس پایه: 12، 14، 16، 18، 20، 24، 28، 32 و 40px.
- متن بدنه line-height حدود 1.75 دارد؛ عنوان‌ها line-height فشرده‌تر دارند.
- اعداد پول، ظرفیت، زمان و شناسه‌ها ترجیحاً tabular/numeric و مقادیر لاتین به شکل LTR isolate می‌شوند.

فایل واقعی فونت باید با مجوز و منبع تأییدشده اضافه شود؛ تا آن زمان fallback مجاز است و نباید فایل فونت ناموجود فرض شود.

## Spacing
مقیاس بر پایه 4px است: 0، 1، 2، 3، 4، 5، 6، 8، 10، 12، 14، 16، 20 و 24 واحد CSS. در کامپوننت‌ها از Token استفاده کنید.

## Border و Radius
- Border پیش‌فرض: 1px؛ تأکیدی: 2px.
- Radius: 4، 6، 10، 16، 20، 24px و pill.
- ارتفاع کنترل‌ها: 32، 40 و 48px.

## Shadow
مقیاس xs، sm، md، lg و focus ring تعریف شده است. Shadow برای سلسله‌مراتب سطح است، نه جایگزین Border.

## Z-index
ترتیب ثابت:
- Dropdown: 1000
- Sticky: 1020
- Fixed: 1030
- Drawer Backdrop: 1040
- Drawer: 1045
- Modal Backdrop: 1050
- Modal: 1055
- Popover: 1070
- Tooltip: 1080
- Toast: 1090

مقادیر Bootstrap باید با این لایه‌ها سازگار بمانند.

## Motion
سه سرعت Fast/Normal/Slow تعریف شده است. هر حرکت باید برای `prefers-reduced-motion` حالت بدون انیمیشن داشته باشد.

## Breakpoints
از Breakpointهای Bootstrap 5.3 استفاده شود: xs، sm، md، lg، xl و xxl. رفتار اصلی پنل Admin در 991.98px به پایین به Drawer/Offcanvas تبدیل می‌شود.

## RTL
از CSS Logical Properties مانند `margin-inline`، `padding-inline`، `inset-inline-start` و border-start استفاده کنید. از left/right مگر در مختصات واقعاً فیزیکی اجتناب شود.
