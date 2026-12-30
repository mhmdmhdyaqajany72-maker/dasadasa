# Data Display Components

این پوشه اجزای نمایش داده مشترک را نگه می‌دارد: Badge، Status Badge، Avatar، Card، Progress، Divider و Data Table. داده‌ها از View Model دریافت می‌شوند؛ این اجزا مالک Query، مرتب‌سازی سمت سرور، مجوز یا وضعیت Domain نیستند.

برای Card ساده از `shared/macros/status.html` استفاده کنید. برای Card پیچیده با نواحی جدا از Template ارثی استفاده شود. Data Table پایه در `shared/macros/tables.html` است و ستون‌ها/ردیف‌ها باید با Semantic Table Markup تولید شوند.
