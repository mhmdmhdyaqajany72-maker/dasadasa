# Design Tokens

تعریف رسمی توکن‌ها در [Foundation Design System](design-system/foundations.md) قرار دارد. فایل‌های پیاده‌سازی:

- `static/css/tokens/colors.css`: رنگ‌های برند.
- `static/css/tokens/typography.css`: Font، اندازه، وزن و line-height.
- `static/css/tokens/spacing.css`: مقیاس فاصله 4px.
- `static/css/tokens/borders.css`: Border، Radius و ارتفاع کنترل.
- `static/css/tokens/shadows.css`: Shadow و Focus Ring.
- `static/css/tokens/z-index.css`: لایه‌های Overlay.
- `static/css/tokens/motion.css`: duration و easing.
- `static/css/themes/light.css` و `dark.css`: توکن‌های معنایی هر Theme.

مقادیر برند با Theme عوض نمی‌شوند؛ مقدار Semantic مانند Primary، Surface، Text و Border با Theme نگاشت می‌شوند. Component نباید رنگ Hex مستقیم تعریف کند.
