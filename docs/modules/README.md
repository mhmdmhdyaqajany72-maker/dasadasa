# کاتالوگ مستندات ماژول‌ها

هر پوشه نماینده یک Bounded Context است. سند هر ماژول هدف، داده مالکیتی، Use Case، قواعد، ارتباط، API، مجوز، event، تست و عملیات را توضیح می‌دهد.

- [هویت و دسترسی](identity/README.md) — identity
- [پروفایل اشخاص و رزومه حرفه‌ای](profiles/README.md) — profiles
- [سازمان‌های حقوقی](organizations/README.md) — organizations
- [مدیریت محتوای عمومی، خانه، اخبار و رویدادها](cms/README.md) — cms
- [ویدئوهای کوتاه](short_videos/README.md) — short_videos
- [دوره‌ها و آموزش‌ها](education/README.md) — education
- [سفارش، پرداخت و حق دسترسی](payments/README.md) — payments
- [آزمون‌ها و ارزیابی](assessments/README.md) — assessments
- [مدارک و اعتبارسنجی](credentials/README.md) — credentials
- [پروژه‌ها و گردش‌کار اجرایی](projects/README.md) — projects
- [فرم‌ها و درخواست‌های همکاری](collaboration/README.md) — collaboration
- [حمایت پروژه و حامیان](sponsorships/README.md) — sponsorships
- [مسابقه‌ها](competitions/README.md) — competitions
- [اعلانات و یادآوری‌ها](notifications/README.md) — notifications
- [فایل‌ها و رسانه‌ها](files/README.md) — files
- [پیوندهای بین‌بخشی](content_links/README.md) — content_links
- [ممیزی و تاریخچه تصمیم‌ها](audit/README.md) — audit

تعامل synchronous از Public Application Service/Query Contract است؛ دسترسی مستقیم به Repository یا ORM داخلی ماژول دیگر ممنوع است. Event برای رخداد و اثر جانبی است و جایگزین همه عملیات فوری نیست.
