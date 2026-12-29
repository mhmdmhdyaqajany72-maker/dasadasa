# داده و واژگان

PostgreSQL منبع اصلی داده پایدار است. هر Bounded Context مالک جداول، Aggregateها، قواعد و Repository خود است؛ پایگاه فیزیکی مشترک به معنی مالکیت همه ماژول‌ها بر همه جدول‌ها نیست. ORM از Domain/Pydantic جداست. ارتباط cross-context با شناسه و Public Contract انجام می‌شود و Foreign Key میان حوزه‌ها نیازمند ADR است. باینری در MinIO/S3 و metadata/access policy در PostgreSQL؛ Redis فقط cache/داده موقت است. پرداخت، مدرک صادرشده و Audit نباید بی‌قاعده cascade delete شوند.
