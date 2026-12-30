# قراردادهای Jinja2

## Loader و Namespace
ریشه Template در src/dasadasa/templates/ است. نام Template نسبت به همین مسیر و با / نوشته می‌شود؛ برای مثال layouts/admin/base.html یا modules/projects/admin/list.html.

## ارث‌بری
صفحه باید از مناسب‌ترین Layout ارث ببرد. صفحه نباید HTML document، Navigation سراسری یا Footer را دوباره تعریف کند.

نمونه:
~~~~jinja2
{% extends "layouts/admin/base.html" %}

{% block title %}مدیریت پروژه‌ها | داسا{% endblock %}

{% block main_content %}
  <h1 class="h3">مدیریت پروژه‌ها</h1>
{% endblock %}
~~~~

## Include، Macro و Component
- Macro برای قطعات کوچک، پارامتریک و بدون چرخه عمر مستقل.
- Include/Component برای بخشی از رابط با مسئولیت مشخص.
- Pattern برای ترکیب چند Component در یک الگوی پرتکرار.
- Layout برای اسکلت کامل صفحه.

هر فایل یک مسئولیت روشن داشته باشد. Macro نباید Query یا تصمیم تجاری اجرا کند.

## Context
صفحه دو دسته داده دریافت می‌کند: ui برای پوسته مشترک و page یا نام View Model اختصاصی برای داده صفحه. ساختار نهایی باید در Python Type Hint و مستند View Model مشخص شود.

از استفاده از متغیرهای پنهان و globalهای متعدد اجتناب شود. Context Processor نباید بدون کنترل به دیتابیس مراجعه کند.

## امنیت
Autoescape برای HTML فعال است. از safe روی محتوای خام کاربر استفاده نکنید. Markdown باید در Backend پاک‌سازی شود و خروجی پاک‌سازی‌شده با قرارداد مشخص به Template برسد. URL فایل خصوصی باید از Endpoint مجاز صادر شود.

CSRF برای تمام عملیات تغییردهنده لازم است. Hidden input یا دکمه مخفی جایگزین بررسی مجوز در Route/Application نیست.

## Filter و Global
Filterهای Jinja باید عمومی، قطعی و بدون Side Effect باشند؛ مانند قالب‌بندی نمایش تاریخ یا متن. منطق Domain، دسترسی به Repository و فراخوانی سرویس خارجی در Filter ممنوع است.

## نام‌گذاری
- فایل‌ها با snake_case.html.
- نام Template به‌صورت مسیر نسبی مانند modules/projects/admin/list.html.
- پوشه محیط: public، workspace یا admin.
- نام فایل صفحه: list.html، detail.html، create.html، edit.html، review.html.
- Component عمومی در shared/components/؛ الگوی چندجزئی در shared/patterns/.

## تست
تمام Templateها باید در تست قابل Compile باشند. صفحات مهم با View Model نمونه و Request معتبر Render شوند. Autoescape، Empty State، خطای مجوز و نبود داده بررسی شود.
