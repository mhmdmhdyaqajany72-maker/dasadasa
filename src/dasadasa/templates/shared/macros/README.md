# Shared Jinja Macros

Macroها قراردادهای HTML قابل استفاده مجدد و بدون وابستگی به ماژول دامنه‌اند.

## فایل‌ها
- buttons.html: Button، Link Button و Icon Button.
- forms.html: Input، Password، Textarea، Select، Checkbox، Radio، Switch، File، Search، Input Group، Error Summary و Form Field.
- icons.html: آیکون‌های SVG داخلی با allowlist نام‌ها.
- status.html: Badge، Alert، Card، Progress، Avatar، Spinner و Empty State.
- overlays.html: Modal، Dropdown و Tabs.
- tables.html: Data Table پایه و Pagination.
- divider.html: Divider افقی/عمودی/عنوان‌دار.
- passwords.html: سازگاری قدیمی Password Field؛ API جدید در forms.html.
- patterns.html: Accordion Item و الگوهای ترکیبی کوچک.

## قرارداد
ورودی‌ها باید صریح، محدود و با default امن باشند. HTML خام کاربر وارد Macro نشود. Autoescape حفظ شود. Macro نباید Query، permission check، تراکنش یا منطق Domain اجرا کند. برای رفتار تعاملی از data attribute و JS Component مربوط استفاده شود.

## نمونه
```jinja2
{% from "shared/macros/forms.html" import input_field %}
{{ input_field("عنوان", "title", required=true, help_text="عنوان پروژه") }}
```

برای نمونه‌سازی واقعی کامپوننت‌ها از صفحه `/_preview/design-system` استفاده کنید.
