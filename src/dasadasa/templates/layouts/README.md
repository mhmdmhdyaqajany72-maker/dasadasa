# Layout Templates

Layoutها پوسته هر سطح رابط را تعریف می‌کنند. `base.html` سند HTML، lang/fa، dir/rtl، Theme، منابع عمومی و blockهای مشترک را نگه می‌دارد. Layoutهای public، auth، workspace، admin و focused از آن ارث می‌برند. Admin از Workspace ارث می‌برد و نواحی مدیریتی را جایگزین می‌کند.

صفحات نباید سند HTML، Navigation سراسری یا Footer را دوباره تعریف کنند. تغییر نام یا ترتیب blockها نیازمند بررسی صفحه‌های فرزند و تست Compile است. Context Panel اختیاری است؛ در صورت عدم نیاز نباید فضای خالی رزرو کند.
