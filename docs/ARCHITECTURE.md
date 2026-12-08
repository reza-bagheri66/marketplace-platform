# معماری کلان

## سبک معماری
Modular Monolith با Django مبنای فعلی است؛ نه Microservices از روز اول.

## مرزهای دامنه
هر اپ باید مسئولیت روشن، مالکیت داده، قواعد دامنه و Service Interface مشخص داشته باشد. اپ دیگر نباید مستقیماً جداول آن را تغییر دهد.

## ارتباطات
- Service Interface برای عملیات هم‌زمان
- Domain Events برای اعلام رخدادهای مهم
- Background Tasks برای پردازش زمان‌بر
- بررسی Transactional Outbox برای انتشار مطمئن رویدادها

## جریان مفهومی
Client Apps / Business Web Suite → API Layer → Django Modular Monolith → Infrastructure

## فناوری‌های پیشنهادی برای بررسی، نه تصمیم قطعی
- PostgreSQL
- PostGIS برای داده مکانی
- Redis و Celery یا جایگزین، بر اساس نیاز
- Django REST Framework برای API
- WebSocket فقط برای نیاز real-time اثبات‌شده

## چندمستاجری و SaaS
حسابداری و انبارداری مستقل باید چندسازمانی و SaaS-ready باشند. انتخاب tenant_id، schema یا database جدا هنوز باز است و باید بر اساس امنیت، هزینه و مقررات انجام شود.

## موبایل
Flutter، React Native یا Native هنوز انتخاب نشده‌اند. ارزیابی GPS پس‌زمینه، اسکن بارکد، نقشه، اعلان و محدودیت‌های سیستم‌عامل لازم است.
