# Module Templates

صفحات هر ماژول در پوشه هم‌نام با Bounded Context Backend نگهداری می‌شوند. صفحه‌ها در صورت نیاز در public، workspace، admin یا focused تفکیک می‌شوند. Template متعلق به یک ماژول نباید Template خصوصی ماژول دیگر را Include کند.

هر پوشه ماژول باید README مختصر شامل هدف، فهرست صفحه‌ها، Layout مصرفی، View Model مورد انتظار، Componentهای مشترک و معیار پذیرش داشته باشد. داده‌ها از Route و View Model می‌آیند؛ Template به Repository یا ORM دسترسی ندارد.

قالب استاندارد مسیر: `modules/<module>/<surface>/<page>.html`.
