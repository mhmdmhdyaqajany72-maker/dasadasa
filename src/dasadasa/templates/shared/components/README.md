# Shared Template Components

این پوشه Wrapperها و Partialهای عمومی کتابخانه را نگه می‌دارد. هیچ Component مشترکی نباید به Bounded Context خاص وابسته شود.

## دسته‌ها
- actions/: Button، Icon Button، Link Button.
- forms/: Input، Textarea، Select، Checkbox، Radio، Switch، Password، File، Search، Form Field و Error Summary.
- navigation/: Brand، Breadcrumb، Topbar، Sidebar و Context Panel.
- data_display/: Badge، Status Badge، Card، Avatar، Progress، Divider، Data Table و Accordion.
- feedback/: Alert، Toast Container، Empty State، Spinner و Skeleton.
- overlays/: Modal، Dropdown، Tooltip و Popover.

## قواعد
- هر کنترل interactive باید type/label/state مشخص داشته باشد.
- لینک برای Navigation؛ Button برای Action.
- Icon-only Button باید accessible name داشته باشد.
- Component داده را فقط نمایش می‌دهد؛ مالک مجوز و تغییر Domain نیست.
- برای تغییر ظاهر از variantهای کنترل‌شده استفاده شود، نه کلاس‌های دلخواه ورودی کاربر.
- هر تغییر باید در Preview و tests/ui پوشش داده شود.
