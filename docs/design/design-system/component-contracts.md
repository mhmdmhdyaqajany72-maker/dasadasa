# Component Contracts

## Naming
نام CSS با پیشوند `dasa-` شروع می‌شود. Macroها snake_case هستند. ID عنصر باید برای هر Instance در صفحه یکتا باشد.

## Button API
`button(label, variant, size, type, disabled, loading, icon_name, block, extra_class)`
- `type` به‌صورت پیش‌فرض button است؛ برای Submit باید صریحاً submit ارسال شود.
- Loading و Disabled عنصر را واقعاً disabled می‌کنند.
- Icon-only باید از `icon_button(label, icon_name, ...)` استفاده کند تا accessible name داشته باشد.
- عملیاتی که Navigation است باید لینک باشد، نه Button؛ از `link_button` استفاده کنید.

## Form API
`input_field(label, name, id, input_type, value, placeholder, help_text, error, required, disabled, readonly, autocomplete, inputmode, maxlength, min, max, step, size, describedby)`

`textarea_field(..., maxlength, show_count)`

`select_field(label, name, options, id, selected, placeholder, help_text, error, required, disabled, multiple, size)`

`checkbox_field` برای کنترل مستقل؛ `checkbox_group` و `radio_group` برای انتخاب‌های مرتبط. گروه باید Fieldset/Legend داشته باشد.

`switch_field(label, name, id, checked, description, disabled)` برای تنظیم Boolean؛ برای قبول شرایط حقوقی از Checkbox استفاده شود، نه Switch.

`password_field` نمایش/پنهان‌سازی با Button مجزا و aria-pressed.

`file_field(label, name, id, accept, help_text, error, required, disabled, multiple, max_bytes)` فقط کنترل سمت مرورگر است. نوع و حجم واقعی و مجوز بارگیری باید در Backend بررسی شوند.

`form_field(field_id, label, required, optional, help_text, error)` با Caller Block برای کنترل‌های سفارشی استفاده می‌شود.

## Feedback API
- `badge(label, variant, size, dot)`
- `alert(message, variant, title, dismissible, icon_name, id)`
- `card(...)` یا `render_card(...)`
- `progress(value, label, show_value, variant, max)`: مقدار به [0,max] محدود می‌شود.
- `avatar(name, src, size, alt)`
- `empty_state(title, description, action_label, action_url, icon_name)`
- Toast با رویداد `dasa:toast` و payload شامل message، variant و duration فعال می‌شود.

## Overlay API
- Modal، Dropdown و Tabs به Bootstrap 5.3 واگذار شده‌اند.
- Tooltip و Popover پس از DOMContentLoaded از طریق JS مشترک راه‌اندازی می‌شوند.
- Tooltip برای توضیح کوتاه است؛ اطلاعات ضروری نباید فقط در Tooltip قرار گیرد.
- Popover فقط محتوای متنی/ایمن می‌گیرد؛ HTML کاربر در آن قرار نگیرد.
- Dropdown عمومی از الگوی لینک/دکمه استفاده می‌کند؛ برای آن role=menu جعل نکنید مگر الگوی کامل keyboard menu پیاده شود.

## Navigation API
Sidebar از `ui.sidebar_groups` استفاده می‌کند. آیتم‌ها label، url، active، icon، count و children اختیاری دارند. Topbar از `ui.page_title`، `ui.theme`، `ui.notification_url` و `ui.context_panel.visible` استفاده می‌کند. Context Panel از title، description و items استفاده می‌کند.

Navigation فقط نمایش است. دسترسی منبع در Route و Application بررسی می‌شود.

## Theme API
`data-bs-theme="light|dark"` روی html قرار می‌گیرد. JS تغییر کاربر را در cookie به نام `dasa_theme` نگه می‌دارد؛ UI Context همان cookie را می‌خواند و در درخواست بعدی Theme را حفظ می‌کند.

## JavaScript Events
- `dasa:toast`: نمایش Toast.
- `dasa:drawer-open`: هماهنگی انحصاری Sidebar و Context Panel.
- `data-dasa-password-toggle`: نمایش/پنهان‌سازی Password.
- `data-dasa-character-count`: شمارنده متن.
- `data-file-name-target`: نمایش نام فایل انتخابی.
- `data-bs-toggle`: رفتارهای Bootstrap Modal/Dropdown/Tabs/Tooltip/Popover.

## State
هر Component باید stateهای normal، hover، focus-visible، active، disabled و در صورت نیاز loading/error/success را تعریف کند. عدم وجود داده، عدم وجود نتیجه جست‌وجو، خطای دریافت و عدم مجوز چهار حالت متفاوت‌اند.
