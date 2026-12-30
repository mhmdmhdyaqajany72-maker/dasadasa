# Form Components

این پوشه ورودی‌های استاندارد و قابل استفاده مجدد فرم را نگه می‌دارد. پیاده‌سازی‌های پایه در `shared/macros/forms.html` هستند و فایل‌های این پوشه Wrapper/Partialهای سطح Template‌اند.

## اجزا
- input.html: Text، Email، Number، Search، URL، Tel، Date، Time، DateTime، Month و Week Input.
- textarea.html: متن چندخطی با محدودیت نویسه و شمارنده اختیاری.
- password_field.html: رمز عبور با کنترل نمایش/پنهان‌سازی.
- select.html: Select بومی و Multi-select.
- checkbox.html: Checkbox مستقل.
- checkbox_group.html: گروه چندانتخابی.
- radio_group.html: گروه تک‌انتخابی.
- switch.html: Toggle Switch.
- input_group.html: ورودی با Prefix/Suffix.
- search_field.html: جست‌وجو.
- file_field.html: فایل با accept، multiple، max_bytes hint و نمایش نام فایل.
- error_summary.html: خلاصه خطاهای فرم.
- form_field.html: ظرف عمومی با Label، Help، Error و Caller Block.

## دسترس‌پذیری
Label باید به ID کنترل متصل باشد. خطا و Help از طریق `aria-describedby` به کنترل مرتبط شوند. Placeholder جایگزین Label نیست. گروه‌های انتخاب از Fieldset و Legend استفاده می‌کنند. اعتبارسنجی سمت سرور مرجع نهایی است.
