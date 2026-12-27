# گزارش AUDIT-03 — استخراج وابستگی‌های بین‌ماژولی

> **وضعیت:** پیش‌نویس تحلیلی برای بررسی مالک؛ در GitHub ثبت شده است.
> **ماهیت:** خروجی کارشناسی و پیشنهادی. هیچ‌یک از روابط، یافته‌ها یا گزینه‌ها تصمیم مصوب نیست و هیچ سند رسمی تغییر نکرده است.
> **مبنای بررسی:** شاخهٔ `main`، Commit `48434ffcce6934ebe1b7e482874bf19490740f34` (۲۰۲۶-۱۲-۱۲، ۱۶:۴۱ UTC).
> **برچسب‌ها:** [RV] = مشاهدهٔ مستقیم متن مخزن · [RA] = استنباط تحلیلی · [RP] = پیشنهاد یا پرسش بازبین
> **نام فایل:** نام ثبت‌شده در `review-reports/README.md` برای این مرحله `03-inter-module-dependencies-review.md` است؛ این گزارش با همان نام نگهداری می‌شود.

---

## ۱. هدف و محدودهٔ مرحله

استخراج و مستندسازی روابط وابستگی میان ۲۹ ماژول فعال بر اساس اسناد رسمی؛ هر رابطه با مبدأ، مقصد، جهت، نوع، دلیل، سناریوی پشتیبان، شواهد، اطمینان و ابهام. در این مرحله فقط **وجود** وابستگی استخراج شده است.

خارج از محدودهٔ این مرحله (و انجام‌نشده): طراحی Service Interface و Domain Event، مرز تراکنش، تحلیل کامل سناریوهای چندماژولی (`AUDIT-04`)، تعیین نوع ارتباط و قرارداد (`AUDIT-05`)، گراف نهایی (`AUDIT-06`)، تحلیل چرخه‌ها (`AUDIT-07`)، استقلال و ترتیب طراحی و پیاده‌سازی.

## ۲. مبنا، اسناد و ماژول‌های بررسی‌شده

| مورد | وضعیت |
|---|---|
| شاخهٔ `main` | Commit `48434ff…` (آخرین Commitها فقط تغییر نام فایل‌های گزارش و فهرست‌اند؛ اسناد ماژولی از `d42ba81` تا اینجا تغییری نداشتند) |
| اسناد ماژولی | هر ۲۹ سند `app-docs/*.md` در این مرحله خوانده شد [RV]. بخش‌های «ممیزی نسخهٔ قدیمی» فقط به‌عنوان شواهد تاریخی استفاده شدند و به‌تنهایی رابطهٔ معماری جدید نساخته‌اند |
| سند مرجع برنامهٔ ممیزی | `docs/ARCHITECTURE_DESIGN_SEQUENCE.md` (تعریف `AUDIT-03` و جدول فرضیهٔ §5) دوباره خوانده شد |
| تصمیمات | `docs/DECISIONS.md` (D-001 تا D-051) در همین جلسه و پیش از این مرحله خوانده شده بود؛ استنادها از همان خوانش است و در این مرحله دوباره خوانده نشد |
| گزارش‌ها و دفتر پیگیری | `review-reports/README.md` و `FOLLOW_UP_REGISTER.md` در ابتدای این مرحله خوانده شدند؛ گزارش‌های ثبت‌شدهٔ مراحل قبل برای ردیابی استفاده شد |
| خوانده نشد | ۴ سند `app-docs/future/`؛ `IMPLEMENTATION_SEQUENCE.md`، `USER_JOURNEY_AND_MODULE_MAPPING.md`، `FINANCIAL_ARCHITECTURE.md`، `LOGISTICS_MODEL.md` (در این مرحله دوباره خوانده نشدند) |

## ۳. روش و تعاریف

**قاعدهٔ جهت.** `A → B` یعنی «A برای بخشی از مسئولیت خود به داده یا قابلیتی از B نیاز دارد». این به معنی import مستقیم، دسترسی به جداول B یا فراخوانی هم‌زمان نیست. این‌که جریان داده «Push» یا «Pull» است، رویدادی است یا فراخوانی، و ارائه‌کنندهٔ قرارداد کیست، در `AUDIT-05` تعیین می‌شود. وقتی سندی نوشته است «A نتیجه را به B اعلام می‌کند»، رابطه به‌صورت `B → A` (B به این داده نیاز دارد) ثبت شده است.

**انواع رابطه** (مطابق `ARCHITECTURE_DESIGN_SEQUENCE.md` §۳):

| نوع | معنا |
|---|---|
| الزامی دامنه‌ای/قراردادی (R) | ماژول برای بخشی از مسئولیت خود به داده/قابلیت ماژول دیگر نیاز دارد |
| اختیاری/سناریومحور (O) | فقط در برخی گردش‌کارها یا هنگام فعال‌بودن یک قابلیت |
| زیرساخت مشترک (I) | ثبت حسابرسی، اطلاع‌رسانی و مانند آن؛ ماژول تولیدکننده به ماژول زیرساختی نیاز دارد |
| فرضیه/نیازمند بررسی (H) | فقط در جدول فرضیهٔ §۵ آمده، یا فقط از یک سمت سند شده، یا مصرف/جهت نامشخص است |

پیش‌نیاز مفهومی (تصمیم باید پیش از طراحی روشن شود) به‌طور جداگانه در بخش‌های یافته‌ها و پرسش‌ها آمده است، نه در جدول روابط. «اطمینان» بر اساس این است که رابطه در سند خود مبدأ و/یا سند مقصد صریحاً آمده باشد (بالا)، فقط در یک سند یا به‌صورت ضمنی آمده باشد (متوسط)، یا فقط در جدول فرضیه یا از استنباط باشد (پایین).

## ۴. خلاصهٔ نتیجه

- **تعداد روابط ثبت‌شده:** 167 رابطهٔ جهت‌دار؛ 83 الزامی، 41 اختیاری، 24 زیرساخت مشترک و 19 فرضیه. جمع روابط دامنه‌ای (الزامی + اختیاری) 124 است.
- **ماژول‌های ارائه‌دهندهٔ بدون وابستگی دامنه‌ای خروجی:** `measurement`، `geo` و `common`. `media_assets` فقط به `accounts` (اختیاری) و `audit` (زیرساخت) وابسته است و `accounts` فقط به `geo` (اختیاری). این با فرضیهٔ جدول §۵ سازگار است [RV].
- **ماژول‌های بیشترین مصرف (وابستگی ورودی دامنه‌ای):** `accounts` (14), `stores` (10), `organizations` (9), `commerce` (9), `catalog` (8), `orders` (8), `payments` (7), `inventory` (6).
- **ماژول‌های بیشترین وابستگی خروجی دامنه‌ای:** `orders` (12), `settlements` (10), `search` (9), `support` (9), `cart` (7), `pos` (7).
- `audit` (15 ماژول ناشر) و `notifications` (10 ناشر) به‌صورت «حوض» عمل می‌کنند؛ هر دو سند صراحتاً می‌گویند ماژول‌های مبدأ نباید به جزئیات داخلی آن‌ها وابسته شوند و `audit` نباید Event Bus/Outbox عمومی باشد [RV].

**یافته‌های مهم (جزئیات در بخش ۹):**

| شناسه | موضوع | نوع | شدت |
|---|---|---|---|
| D3-01 | مجموعهٔ وابستگی Business Management Suite به ماژول‌های سمت Marketplace (`commerce`، اختیاری `catalog`) | Risk | Medium |
| D3-02 | وابستگی‌هایی که مصرف‌کننده دارد اما ارائه‌دهنده‌اش در هیچ سندی نامبرده نشده است (پنج مورد) | Design Gap | High (برای هزینهٔ ارسال)، Medium (بقیه) |
| D3-03 | گره‌های پروفیل بالای وابستگی خروجی (`orders` و مانند آن) | Risk (مشاهده) | Medium |
| D3-04 | هفت زوج وابستگی دوطرفه و چهار ابهام جهت، کاندیدای `AUDIT-07` | Risk | Medium |
| D3-05 | روابط مستندشده فقط از یک سمت | Design Gap (مستندسازی) | Low |
| D3-06 | لایهٔ API/Composition وابستگی‌های مستند دارد اما گره ماژولی ندارد | Design Gap | Medium |

## ۵. روابط استخراج‌شده

> هر ردیف یک رابطهٔ جهت‌دار است. «شواهد» مسیر سند و بخش آن است [RV]. «ابهام» فقط موارد باز و پرسش‌های مربوط را می‌آورد؛ طراحی قرارداد یا راه‌حل در این مرحله ارائه نشده است. نوع «فرضیه» به معنی رابطهٔ تأییدنشده است و نباید در گراف نهایی به‌عنوان قطعی وارد شود.

| شناسه | مبدأ → مقصد | نوع | دلیل و سناریوی پشتیبان | شواهد | اطمینان | ابهام / پرسش باز |
|---|---|---|---|---|---|---|
| E-001 | `accounts` → `geo` | اختیاری/سناریومحور | اعتبارسنجی/استانداردسازی نشانی و محاسبه فاصله برای دفترچه نشانی | accounts.md (تصمیم دفترچه نشانی)؛ geo.md §3.1 | بالا | قرارداد باز |
| E-002 | `accounts` → `audit` | فرضیه/نیازمند بررسی | فرضیهٔ جدول §5 (در accounts.md ذکر نشده) | ARCH_SEQ §5 | پایین | — |
| E-003 | `accounts` → `notifications` | فرضیه/نیازمند بررسی | فرضیهٔ جدول §5 (در accounts.md ذکر نشده) | ARCH_SEQ §5 | پایین | — |
| E-004 | `organizations` → `accounts` | الزامی دامنه‌ای/قراردادی | عضویت به هویت شخص ارجاع می‌دهد | organizations.md ارتباطات؛ accounts.md ارتباطات | بالا | — |
| E-005 | `organizations` → `verification` | اختیاری/سناریومحور | دریافت نتیجهٔ احراز سازمان (جهت دوم رابطه با verification→organizations) | organizations.md ارتباطات | متوسط | جهت و سازوکار دریافت نتیجه باز |
| E-006 | `organizations` → `geo` | فرضیه/نیازمند بررسی | داده مرجع/خدمات مکانی برای نشانی حقوقی سازمان | geo.md §3.2 و §7 (فقط در geo.md آمده) | پایین | organizations.md آن را ذکر نمی‌کند |
| E-007 | `organizations` → `audit` | زیرساخت مشترک | رویدادهای حساس سازمان، عضویت، نقش | organizations.md ارتباطات | بالا | — |
| E-008 | `verification` → `accounts` | الزامی دامنه‌ای/قراردادی | هویت شخص موضوع بررسی | verification.md §9 | بالا | — |
| E-009 | `verification` → `organizations` | الزامی دامنه‌ای/قراردادی | سازمان و عضویت‌ها به‌عنوان موضوع/زمینه بررسی | verification.md §9؛ organizations.md ارتباطات | بالا | زوج دوطرفه با organizations→verification |
| E-010 | `verification` → `media_assets` | الزامی دامنه‌ای/قراردادی | فایل مدارک؛ پیوند معنایی در verification | verification.md §2،§9؛ media_assets.md | بالا | — |
| E-011 | `verification` → `stores` | اختیاری/سناریومحور | اعلام تصمیم صنف/صلاحیت به stores؛ زمینهٔ فروشگاه برای درخواست تغییر صنف | verification.md §9؛ stores.md §5 | متوسط | زوج دوطرفه با stores→verification |
| E-012 | `verification` → `logistics` | فرضیه/نیازمند بررسی | ارجاع به خودرو/اطلاعات عملیاتی پیک برای بررسی صلاحیت | verification.md §2 | پایین | نیاز به قرارداد از logistics باز است |
| E-013 | `verification` → `notifications` | زیرساخت مشترک | درخواست تکمیل مدرک، نتیجه، هشدار انقضا | verification.md §9؛ notifications.md §5 | بالا | — |
| E-014 | `verification` → `audit` | زیرساخت مشترک | رویدادهای قابل حسابرسی | verification.md §9 | بالا | — |
| E-015 | `stores` → `organizations` | الزامی دامنه‌ای/قراردادی | هر فروشگاه/عمده‌فروش متعلق به یک سازمان | stores.md §1،§3،§6؛ organizations.md | بالا | رابطه سازمان–فروشگاه–شعبه باز (M2-05) |
| E-016 | `stores` → `verification` | الزامی دامنه‌ای/قراردادی | دریافت نتیجهٔ صلاحیت و اعمال اثر عملیاتی توسط خود stores؛ درخواست تغییر صنف از مسیر verification | stores.md §5،§6؛ verification.md §2 | بالا | زوج دوطرفه با verification→stores |
| E-017 | `stores` → `geo` | الزامی دامنه‌ای/قراردادی | موقعیت، محدودهٔ خدمات و جست‌وجوی مکانی | stores.md §2،§6؛ geo.md §3.3 | بالا | — |
| E-018 | `stores` → `accounts` | اختیاری/سناریومحور | شناسهٔ اشخاص در صورت نیاز | stores.md §6 | متوسط | — |
| E-019 | `stores` → `media_assets` | اختیاری/سناریومحور | لوگو/تصاویر؛ پیوند معنایی در stores | media_assets.md (ارتباط با Stores)؛ stores.md §9 | متوسط | stores.md قرارداد صریح ندارد |
| E-020 | `catalog` → `measurement` | الزامی دامنه‌ای/قراردادی | واحد و نسخهٔ واحد در تعریف گونه/واحد عرضه | catalog.md §2.6،§4؛ measurement.md §4 | بالا | — |
| E-021 | `catalog` → `media_assets` | الزامی دامنه‌ای/قراردادی | فایل رسانه؛ پیوند معنایی با revision در catalog | catalog.md §2.11،§4؛ media_assets.md | بالا | — |
| E-022 | `catalog` → `accounts` | اختیاری/سناریومحور | شناسهٔ عامل (نقش‌های داخلی در خود catalog؛ M2-03) | catalog.md §4 | متوسط | — |
| E-023 | `catalog` → `notifications` | زیرساخت مشترک | اعلام تغییر اطلاعات مرجع به کسب‌وکار | catalog.md §4 و تصمیم تأییدشده | بالا | — |
| E-024 | `catalog` → `audit` | زیرساخت مشترک | رخدادهای منتخب به audit؛ تاریخچهٔ دامنه‌ای جدا | catalog.md §2.12،§4 | بالا | — |
| E-025 | `catalog` → `inventory` | فرضیه/نیازمند بررسی | دریافت اطلاعات Business Item برای بررسی پیشنهاد افزودن به Catalog عمومی (مبدأ ارسال درخواست نامشخص) | catalog.md تصمیم تأییدشده؛ inventory.md | پایین | سازوکار و مبدأ ارسال باز |
| E-026 | `media_assets` → `accounts` | اختیاری/سناریومحور | ارجاع به بارگذار/بررسی‌کننده | media_assets.md (ارتباط با Accounts) | بالا | — |
| E-027 | `media_assets` → `audit` | زیرساخت مشترک | رخدادهای رسانه‌ای مشمول سیاست حسابرسی | media_assets.md (ارتباط با Audit) | بالا | — |
| E-028 | `search` → `catalog` | الزامی دامنه‌ای/قراردادی | داده مرجع محصول برای نمایه | search.md §2،§3.1 | بالا | — |
| E-029 | `search` → `commerce` | الزامی دامنه‌ای/قراردادی | Offer و شرایط تجاری برای نمایه | search.md §2 | بالا | — |
| E-030 | `search` → `pricing` | الزامی دامنه‌ای/قراردادی | داده/نتیجهٔ قیمت برای بازیابی و نمایش | search.md §2،§3.1 | بالا | در جدول §5 نیامده |
| E-031 | `search` → `stores` | الزامی دامنه‌ای/قراردادی | فروشگاه، شعبه، موقعیت | search.md §2،§3.2 | بالا | — |
| E-032 | `search` → `inventory` | اختیاری/سناریومحور | snapshot مشتق دسترس‌پذیری؛ بررسی معتبر هنگام حساسیت | search.md §3.6 | بالا | تازگی و fail-open/closed باز |
| E-033 | `search` → `geo` | الزامی دامنه‌ای/قراردادی | جست‌وجوی مکانی ترکیبی | search.md §3.2 | بالا | مرز Search/Geo باز |
| E-034 | `search` → `b2b` | الزامی دامنه‌ای/قراردادی | اعمال محدودیت دسترسی B2B در Backend (عدم افشا از شمارنده/پیشنهاد) | search.md §3.3 | بالا | — |
| E-035 | `search` → `advertising` | اختیاری/سناریومحور | ترکیب نتایج حمایت‌شده در جست‌وجو | search.md §3.4 | بالا | advertising.md جهت را صریح نمی‌گوید |
| E-036 | `search` → `reviews` | اختیاری/سناریومحور | سیگنال امتیاز برای فیلتر/رتبه‌بندی پس از تعریف قرارداد | search.md §3.5؛ reviews.md §4 | بالا | — |
| E-037 | `advertising` → `catalog` | اختیاری/سناریومحور | اطلاعات مرجع برای انتخاب/اعتبارسنجی محتوای تبلیغ | advertising.md ارتباط | متوسط | — |
| E-038 | `advertising` → `commerce` | اختیاری/سناریومحور | انتخاب Offer برای تبلیغ | advertising.md؛ ARCH_SEQ §5 | متوسط | — |
| E-039 | `advertising` → `stores` | اختیاری/سناریومحور | وضعیت و صلاحیت فروشگاه برای نمایش | advertising.md ارتباط | متوسط | — |
| E-040 | `advertising` → `payments` | الزامی دامنه‌ای/قراردادی | دریافت هزینهٔ تبلیغ | advertising.md؛ payments.md | بالا | — |
| E-041 | `advertising` → `organizations` | فرضیه/نیازمند بررسی | هویت تبلیغ‌دهنده (MVP مدیریت‌شده توسط پلتفرم) | advertising.md (صریح نیست) | پایین | — |
| E-042 | `advertising` → `notifications` | زیرساخت مشترک | پیام وضعیت کمپین/عملیات تبلیغاتی | notifications.md §5 (advertising.md ذکر نمی‌کند) | متوسط | یک‌سویه |
| E-043 | `commerce` → `catalog` | الزامی دامنه‌ای/قراردادی | Offer به محصول/گونه و بسته‌بندی مرجع ارجاع می‌دهد | commerce.md مرزبندی؛ ARCHITECTURE_DESIGN_SEQUENCE §5 | بالا | — |
| E-044 | `commerce` → `stores` | الزامی دامنه‌ای/قراردادی | Offer متعلق به فروشگاه | ARCH_SEQ §5؛ commerce.md ارتباطات | متوسط | — |
| E-045 | `commerce` → `inventory` | الزامی دامنه‌ای/قراردادی | دریافت نتیجهٔ دسترس‌پذیری برای وضعیت Offer | commerce.md؛ inventory.md ارتباطات | بالا | نگاشت Offer↔Business Item باز (M2-04) |
| E-046 | `commerce` → `pricing` | الزامی دامنه‌ای/قراردادی | ارجاع به قیمت‌ها از طریق شناسه/قرارداد | commerce.md اصل؛ ARCH_SEQ §5 | متوسط | زوج دوطرفه با pricing→commerce |
| E-047 | `commerce` → `measurement` | اختیاری/سناریومحور | واحد استاندارد در بسته‌بندی تجاری (بیشتر از مسیر catalog) | measurement.md §4 | پایین | — |
| E-048 | `commerce` → `organizations` | فرضیه/نیازمند بررسی | فرضیهٔ جدول §5 | ARCH_SEQ §5 (در commerce.md ذکر نشده) | پایین | نیازمند تأیید |
| E-049 | `pricing` → `commerce` | الزامی دامنه‌ای/قراردادی | شرایط عرضه به‌عنوان ورودی محاسبه | pricing.md مسئولیت؛ ARCH_SEQ §5 | بالا | زوج دوطرفه با commerce→pricing؛ مسئلهٔ D3-04 |
| E-050 | `pricing` → `store_promotion` | الزامی دامنه‌ای/قراردادی | مصرف قواعد تخفیف فروشنده | pricing.md مرزبندی؛ store_promotion.md | بالا | — |
| E-051 | `pricing` → `platform_promotions` | الزامی دامنه‌ای/قراردادی | مصرف قواعد تخفیف پلتفرم (فقط Marketplace) | pricing.md؛ platform_promotions.md | بالا | — |
| E-052 | `store_promotion` → `commerce` | الزامی دامنه‌ای/قراردادی | تشخیص Offer/اقلام مشمول | store_promotion.md ارتباط؛ ARCH_SEQ §5 | بالا | برای کانال حضوری مرجع Offer یا Business Item؟ (D3-04) |
| E-053 | `store_promotion` → `accounts` | الزامی دامنه‌ای/قراردادی | شناسایی کاربر | store_promotion.md | بالا | — |
| E-054 | `store_promotion` → `organizations` | الزامی دامنه‌ای/قراردادی | مالک کسب‌وکار و مجوز تعریف تخفیف | store_promotion.md مالکیت و دسترسی | بالا | — |
| E-055 | `store_promotion` → `audit` | زیرساخت مشترک | ثبت تغییرات حساس (باز) | store_promotion.md موارد باز | پایین | — |
| E-056 | `platform_promotions` → `catalog` | الزامی دامنه‌ای/قراردادی | واجدشرایطی بر اساس داده مرجع | platform_promotions.md؛ ARCH_SEQ §5 | بالا | — |
| E-057 | `platform_promotions` → `commerce` | الزامی دامنه‌ای/قراردادی | واجدشرایطی بر اساس Offer | platform_promotions.md؛ ARCH_SEQ §5 | بالا | — |
| E-058 | `platform_promotions` → `payments` | اختیاری/سناریومحور | فقط اگر جریان پرداخت/بازپرداخت لازم شود | platform_promotions.md | متوسط | — |
| E-059 | `platform_promotions` → `audit` | زیرساخت مشترک | رخدادهای حساس چرخهٔ کمپین | platform_promotions.md | بالا | — |
| E-060 | `b2b` → `commerce` | الزامی دامنه‌ای/قراردادی | شرایط غیرقیمتی Offer (حداقل/گام، شرایط اعتباری) | b2b.md اصول؛ commerce.md | بالا | — |
| E-061 | `b2b` → `pricing` | الزامی دامنه‌ای/قراردادی | قیمت عمده و پلکانی | b2b.md اصول | بالا | — |
| E-062 | `b2b` → `stores` | الزامی دامنه‌ای/قراردادی | داده و انتساب صنف‌های تأییدشده (stores منبع صنف) | b2b.md صنف؛ stores.md §2 | بالا | در جدول §5 نیامده |
| E-063 | `b2b` → `verification` | الزامی دامنه‌ای/قراردادی | وضعیت صلاحیت معتبر و صنف‌های تأییدشده | b2b.md صنف؛ verification.md | بالا | — |
| E-064 | `b2b` → `organizations` | الزامی دامنه‌ای/قراردادی | شناسه و عضویت سازمانی طرفین | b2b.md؛ organizations.md | بالا | — |
| E-065 | `b2b` → `notifications` | زیرساخت مشترک | درخواست/تأیید/رد/تعلیق/خاتمهٔ رابطهٔ همکاری | notifications.md §5 (b2b.md ذکر نمی‌کند) | متوسط | یک‌سویه |
| E-066 | `cart` → `accounts` | الزامی دامنه‌ای/قراردادی | شناسایی کاربر و اتصال سبد پس از ورود | cart.md ارتباطات | بالا | محل ادغام سبد مهمان باز |
| E-067 | `cart` → `catalog` | الزامی دامنه‌ای/قراردادی | ارجاع به محصول/گونه | cart.md ارتباطات | بالا | در جدول §5 نیامده |
| E-068 | `cart` → `commerce` | الزامی دامنه‌ای/قراردادی | Offer و شرایط خرید | cart.md؛ ARCH_SEQ §5 | بالا | — |
| E-069 | `cart` → `pricing` | الزامی دامنه‌ای/قراردادی | قیمت و تخفیف (از مسیر pricing) | cart.md؛ ARCH_SEQ §5 | بالا | — |
| E-070 | `cart` → `inventory` | الزامی دامنه‌ای/قراردادی | بررسی دسترس‌پذیری؛ رزرو فقط «در صورت تصویب» | cart.md؛ inventory.md | بالا | اختلاف رزرو cart/inventory (M2-06) |
| E-071 | `cart` → `b2b` | اختیاری/سناریومحور | نمایش قابلیت خرید Offer عمده | cart.md؛ b2b.md | بالا | در جدول §5 نیامده |
| E-072 | `cart` → `orders` | الزامی دامنه‌ای/قراردادی | ارسال درخواست Checkout؛ مالک سفارش orders | cart.md ارتباطات؛ orders.md | بالا | جهت فراخوانی نسبت به جدول §5 تأیید شود |
| E-073 | `cart` → `store_promotion` | فرضیه/نیازمند بررسی | فرضیهٔ جدول §5 (در cart.md تخفیف از مسیر pricing است) | ARCH_SEQ §5 | پایین | اصلاح جدول |
| E-074 | `cart` → `platform_promotions` | فرضیه/نیازمند بررسی | همان بالا | ARCH_SEQ §5 | پایین | اصلاح جدول |
| E-075 | `orders` → `accounts` | الزامی دامنه‌ای/قراردادی | هویت مشتری و دسترسی کنترل‌شده به دفترچه نشانی؛ Snapshot در orders | orders.md ارتباطات؛ accounts.md | بالا | در جدول §5 نیامده |
| E-076 | `orders` → `organizations` | الزامی دامنه‌ای/قراردادی | کنترل دسترسی سمت فروشنده | orders.md؛ organizations.md | بالا | در جدول §5 نیامده |
| E-077 | `orders` → `stores` | الزامی دامنه‌ای/قراردادی | ارجاع و Snapshot فروشگاه/شعبه | orders.md | بالا | در جدول §5 نیامده |
| E-078 | `orders` → `cart` | فرضیه/نیازمند بررسی | جهت جایگزین: orders ورودی Checkout را از cart «بگیرد» (در cart.md: cart درخواست را ارسال می‌کند) | ARCH_SEQ §5 (orders: «cart به‌عنوان یکی از ورودی‌ها»)؛ cart.md ارتباطات | متوسط | جهت فراخوانی در AUDIT-05 |
| E-079 | `orders` → `commerce` | الزامی دامنه‌ای/قراردادی | شرایط Offer پذیرفته‌شده | orders.md؛ ARCH_SEQ §5 | بالا | — |
| E-080 | `orders` → `pricing` | الزامی دامنه‌ای/قراردادی | نتیجهٔ قیمت و منبع تأمین تخفیف در Snapshot | orders.md؛ pricing.md | بالا | — |
| E-081 | `orders` → `catalog` | الزامی دامنه‌ای/قراردادی | مرجع محصول در Snapshot | orders.md | بالا | در جدول §5 نیامده |
| E-082 | `orders` → `measurement` | الزامی دامنه‌ای/قراردادی | واحد و نسخه در Snapshot | orders.md | بالا | در جدول §5 نیامده |
| E-083 | `orders` → `b2b` | الزامی دامنه‌ای/قراردادی | نتیجهٔ صلاحیت معامله پیش از پذیرش سفارش عمده | orders.md؛ b2b.md | بالا | در جدول §5 نیامده |
| E-084 | `orders` → `inventory` | الزامی دامنه‌ای/قراردادی | هماهنگی ایجاد/نهایی‌سازی/آزادسازی رزرو | orders.md؛ inventory.md | بالا | جدول §5: اختیاری |
| E-085 | `orders` → `payments` | الزامی دامنه‌ای/قراردادی | دریافت وضعیت و مرجع پرداخت | orders.md؛ payments.md | بالا | جدول §5: اختیاری؛ زوج با payments→orders |
| E-086 | `orders` → `logistics` | الزامی دامنه‌ای/قراردادی | هماهنگی اجرای تحویل و دریافت نتیجهٔ تحویل | orders.md؛ logistics.md | بالا | زوج دوطرفه با logistics→orders |
| E-087 | `orders` → `returns` | اختیاری/سناریومحور | نمایش خلاصهٔ وضعیت مرجوعی | orders.md | متوسط | زوج دوطرفه با returns→orders |
| E-088 | `orders` → `geo` | فرضیه/نیازمند بررسی | اعتبارسنجی/تکمیل مقصد | geo.md §3.4،§7 (در orders.md تأیید نشد) | پایین | — |
| E-089 | `orders` → `store_promotion` | فرضیه/نیازمند بررسی | ثبت نتیجه تخفیف فروشنده در Snapshot (از مسیر pricing) | store_promotion.md | پایین | — |
| E-090 | `orders` → `platform_promotions` | فرضیه/نیازمند بررسی | ثبت نتیجه و منبع تأمین تخفیف پلتفرم | platform_promotions.md | پایین | — |
| E-091 | `orders` → `notifications` | زیرساخت مشترک | رویدادهای ثبت/تغییر/لغو سفارش | orders.md؛ notifications.md §5 | بالا | — |
| E-092 | `orders` → `audit` | زیرساخت مشترک | رویدادهای حساس سفارش | orders.md | بالا | — |
| E-093 | `payments` → `orders` | الزامی دامنه‌ای/قراردادی | نگهداری مرجع سفارش و نتیجهٔ تراکنش | payments.md مالکیت؛ ARCH_SEQ §5 (مستقل از چرخه سفارش) | متوسط | زوج دوطرفه؛ فقط ارجاع در سمت payments |
| E-094 | `payments` → `notifications` | زیرساخت مشترک | اعلام نتیجهٔ معتبر پرداخت/بازپرداخت | payments.md؛ notifications.md §5 | بالا | — |
| E-095 | `payments` → `audit` | زیرساخت مشترک | تراکنش و بازپرداخت حساس | payments.md | بالا | — |
| E-096 | `settlements` → `orders` | الزامی دامنه‌ای/قراردادی | منبع تعهد مالی | settlements.md §4.4،§9 | بالا | — |
| E-097 | `settlements` → `returns` | الزامی دامنه‌ای/قراردادی | اثر مرجوعی تأییدشده بر تعهد | settlements.md §4.5 | بالا | در جدول §5 نیامده |
| E-098 | `settlements` → `payments` | الزامی دامنه‌ای/قراردادی | نتیجهٔ معتبر پرداخت/بازپرداخت برای تخصیص | settlements.md §4.1؛ payments.md | بالا | — |
| E-099 | `settlements` → `logistics` | الزامی دامنه‌ای/قراردادی | تحویل معتبر/عملکرد برای تعهد دستمزد پیک | settlements.md §4.6؛ logistics.md | بالا | — |
| E-100 | `settlements` → `commerce` | اختیاری/سناریومحور | شرایط اعتباری Offer برای سررسید | settlements.md §4.7 | بالا | در جدول §5 نیامده |
| E-101 | `settlements` → `b2b` | اختیاری/سناریومحور | اطلاعات معامله عمده | settlements.md §4.7،§9 | متوسط | در جدول §5 نیامده |
| E-102 | `settlements` → `support` | الزامی دامنه‌ای/قراردادی | نتیجهٔ رسیدگی به اختلاف مالی | settlements.md §4.8،§6 | بالا | زوج دوطرفه با support→settlements |
| E-103 | `settlements` → `pos` | اختیاری/سناریومحور | فقط در سناریوی ایجاد تعهد پلتفرمی از فروش حضوری؛ نه عمومی | settlements.md §4.2،§9 | بالا | — |
| E-104 | `settlements` → `store_promotion` | الزامی دامنه‌ای/قراردادی | اجزای تخفیف تأمین‌شده توسط فروشنده | store_promotion.md مالکیت مالی | بالا | قرارداد باز |
| E-105 | `settlements` → `platform_promotions` | الزامی دامنه‌ای/قراردادی | اجزای تخفیف تأمین‌شده توسط پلتفرم | platform_promotions.md مالکیت مالی | بالا | قرارداد باز |
| E-106 | `settlements` → `advertising` | فرضیه/نیازمند بررسی | اثر مالی تبلیغ «در صورت نیاز» | advertising.md ارتباط (settlements.md ذکر نمی‌کند) | پایین | — |
| E-107 | `settlements` → `notifications` | زیرساخت مشترک | ایجاد تعهد، سررسید، نتیجه | notifications.md §5 (settlements.md ذکر نمی‌کند) | متوسط | یک‌سویه |
| E-108 | `settlements` → `audit` | زیرساخت مشترک | رخدادهای مالی مهم | settlements.md §4.9 | بالا | — |
| E-109 | `returns` → `orders` | الزامی دامنه‌ای/قراردادی | ارجاع به سفارش و اقلام | returns.md §7؛ ARCH_SEQ §5 | بالا | — |
| E-110 | `returns` → `media_assets` | الزامی دامنه‌ای/قراردادی | شواهد مرجوعی | returns.md §7 | بالا | در جدول §5 نیامده |
| E-111 | `returns` → `inventory` | الزامی دامنه‌ای/قراردادی | دریافت فیزیکی و تعیین تکلیف کالا | returns.md §7 | بالا | — |
| E-112 | `returns` → `logistics` | اختیاری/سناریومحور | حمل برگشتی در صورت نیاز | returns.md §7 | بالا | — |
| E-113 | `returns` → `payments` | الزامی دامنه‌ای/قراردادی | درخواست و پیگیری بازپرداخت | returns.md §7 | بالا | — |
| E-114 | `returns` → `notifications` | زیرساخت مشترک | وضعیت و نتیجه | returns.md §7 | بالا | — |
| E-115 | `returns` → `audit` | زیرساخت مشترک | تصمیم‌ها و تغییرات حساس | returns.md §7 | بالا | — |
| E-116 | `inventory` → `measurement` | الزامی دامنه‌ای/قراردادی | واحد و تبدیل استاندارد | inventory.md ارتباطات؛ measurement.md §4 | بالا | — |
| E-117 | `inventory` → `organizations` | الزامی دامنه‌ای/قراردادی | زمینه و دسترسی کسب‌وکار | inventory.md ارتباطات | بالا | — |
| E-118 | `inventory` → `stores` | اختیاری/سناریومحور | محل/شعبه برای کسب‌وکار متصل؛ لینک انبار–فروشگاه | inventory.md؛ stores.md §4 | متوسط | باز (M2-05) |
| E-119 | `inventory` → `catalog` | اختیاری/سناریومحور | اتصال اختیاری Business Item و همگام‌سازی فیلدهای مرجع؛ عرضه در Marketplace مستلزم اتصال | inventory.md؛ catalog.md تصمیم؛ D-050 | بالا | جدول §5 آن را «الزامی» نوشته |
| E-120 | `inventory` → `notifications` | فرضیه/نیازمند بررسی | اعلان تغییر مرجع به فروشگاه (ارسال‌کننده نامشخص) | inventory.md؛ catalog.md تصمیم | پایین | — |
| E-121 | `pos` → `inventory` | الزامی دامنه‌ای/قراردادی | کالا و موجودی؛ اعلام اثر فروش و کاهش موجودی | pos.md مرز؛ inventory.md | بالا | — |
| E-122 | `pos` → `pricing` | الزامی دامنه‌ای/قراردادی | قیمت معتبر فروش حضوری | pos.md؛ pricing.md | بالا | — |
| E-123 | `pos` → `store_promotion` | الزامی دامنه‌ای/قراردادی | تخفیف‌های مجاز کانال حضوری | pos.md؛ store_promotion.md | بالا | جدول §5: اختیاری |
| E-124 | `pos` → `organizations` | الزامی دامنه‌ای/قراردادی | عضویت و مجوز کاربران | pos.md؛ organizations.md | بالا | — |
| E-125 | `pos` → `measurement` | الزامی دامنه‌ای/قراردادی | واحد و تبدیل در فروش حضوری | pos.md؛ measurement.md §4 | بالا | در جدول §5 نیامده |
| E-126 | `pos` → `accounts` | اختیاری/سناریومحور | هویت صندوقدار/کاربر (ضمنی) | pos.md (صریح نیست)؛ D-048 | متوسط | دسترسی در حالت آفلاین باز |
| E-127 | `pos` → `stores` | اختیاری/سناریومحور | شناسه‌ها فقط هنگام اتصال اختیاری به Marketplace | pos.md؛ stores.md §6 | بالا | — |
| E-128 | `pos` → `audit` | زیرساخت مشترک | «ثبت سوابق با همکاری audit» | pos.md | بالا | با مرز D-049 و audit.md هم‌خوان نیست (M2-07) |
| E-129 | `pos` → `catalog` | فرضیه/نیازمند بررسی | مدل کالا/بارکد (باز) | pos.md موارد باز | پایین | — |
| E-130 | `platform_accounting` → `payments` | الزامی دامنه‌ای/قراردادی | آثار مالی تراکنش/بازپرداخت | platform_accounting.md §4.1،§5 | بالا | — |
| E-131 | `platform_accounting` → `settlements` | الزامی دامنه‌ای/قراردادی | اطلاعات تعهد/تسویه | platform_accounting.md §4.2 | بالا | — |
| E-132 | `platform_accounting` → `orders` | اختیاری/سناریومحور | مبالغ و شرایط معتبر سفارش | platform_accounting.md §4.3 | بالا | — |
| E-133 | `platform_accounting` → `returns` | اختیاری/سناریومحور | اثر مرجوعی بر حسابداری شرکت | platform_accounting.md §4.3؛ returns.md | بالا | — |
| E-134 | `platform_accounting` → `advertising` | اختیاری/سناریومحور | هزینه/درآمد کمپین تبلیغ | platform_accounting.md §4.4 | بالا | — |
| E-135 | `platform_accounting` → `platform_promotions` | اختیاری/سناریومحور | اثر مالی تخفیف تأمین‌شده توسط پلتفرم | platform_accounting.md §4.7؛ platform_promotions.md | بالا | — |
| E-136 | `platform_accounting` → `pos` | فرضیه/نیازمند بررسی | پیش‌فرض نیست؛ فقط اگر اثر واقعی شرکت و قرارداد جدا باشد | platform_accounting.md §4.5 | متوسط | — |
| E-137 | `platform_accounting` → `inventory` | فرضیه/نیازمند بررسی | پیش‌فرض نیست؛ مانند بالا | platform_accounting.md §4.5 | متوسط | — |
| E-138 | `platform_accounting` → `audit` | زیرساخت مشترک | تکمیل‌کنندهٔ audit عمومی | platform_accounting.md §2.5،§4.6 | بالا | — |
| E-139 | `logistics` → `orders` | الزامی دامنه‌ای/قراردادی | مجوز اجرای تحویل/اقلام قابل تحویل | logistics.md §2،§6؛ ARCH_SEQ §5 | بالا | زوج دوطرفه با orders→logistics |
| E-140 | `logistics` → `stores` | الزامی دامنه‌ای/قراردادی | نقاط جمع‌آوری/تحویل و اطلاعات عملیاتی فروشگاه | logistics.md §2؛ stores.md §6 | بالا | در جدول §5 نیامده |
| E-141 | `logistics` → `accounts` | الزامی دامنه‌ای/قراردادی | هویت پیک | logistics.md §2؛ accounts.md | بالا | — |
| E-142 | `logistics` → `organizations` | اختیاری/سناریومحور | عضویت ناوگان (پیک مستقل نیاز ندارد) | logistics.md §2؛ organizations.md | بالا | — |
| E-143 | `logistics` → `verification` | الزامی دامنه‌ای/قراردادی | نتیجهٔ صلاحیت پیک/خودرو و اعمال اثر | logistics.md §2،§6؛ verification.md | بالا | — |
| E-144 | `logistics` → `geo` | الزامی دامنه‌ای/قراردادی | فاصله، محدوده و مسیر | logistics.md §2؛ geo.md §3.5 | بالا | — |
| E-145 | `logistics` → `inventory` | فرضیه/نیازمند بررسی | عملیات جمع‌آوری (فرضیهٔ جدول §5) | logistics.md §2 (قرارداد صریح نیست) | پایین | — |
| E-146 | `logistics` → `notifications` | زیرساخت مشترک | رویدادهای عملیاتی منتخب | notifications.md §5 (logistics.md ذکر نمی‌کند) | متوسط | یک‌سویه |
| E-147 | `notifications` → `accounts` | الزامی دامنه‌ای/قراردادی | شناسه و اطلاعات تماس مجاز | notifications.md §2،§5 | بالا | — |
| E-148 | `notifications` → `audit` | زیرساخت مشترک | رخدادهای مهم اعلان | notifications.md §5 | بالا | — |
| E-149 | `notifications` → `geo` | اختیاری/سناریومحور | انتخاب مخاطب/ناحیه (در صورت نیاز) | notifications.md §5 | پایین | — |
| E-150 | `reviews` → `accounts` | الزامی دامنه‌ای/قراردادی | شناسهٔ نویسنده | reviews.md §4 | بالا | — |
| E-151 | `reviews` → `orders` | الزامی دامنه‌ای/قراردادی | شواهد خرید/تحویل برای صلاحیت ثبت نظر | reviews.md §3،§4 | بالا | — |
| E-152 | `reviews` → `logistics` | الزامی دامنه‌ای/قراردادی | شواهد تحویل برای ارزیابی پیک | reviews.md §4 | بالا | تحویل جزئی باز |
| E-153 | `reviews` → `catalog` | اختیاری/سناریومحور | موضوع ارزیابی: محصول | reviews.md §4 | متوسط | — |
| E-154 | `reviews` → `stores` | اختیاری/سناریومحور | موضوع ارزیابی: فروشگاه | reviews.md §4 | متوسط | — |
| E-155 | `reviews` → `audit` | اختیاری/سناریومحور | رخدادهای مهم بر اساس سیاست | reviews.md §4 | متوسط | — |
| E-156 | `support` → `accounts` | الزامی دامنه‌ای/قراردادی | هویت درخواست‌دهنده | support.md §3 | بالا | — |
| E-157 | `support` → `organizations` | الزامی دامنه‌ای/قراردادی | هویت سازمان | support.md §3 | بالا | — |
| E-158 | `support` → `orders` | اختیاری/سناریومحور | زمینهٔ وضعیت سفارش | support.md §3 | متوسط | — |
| E-159 | `support` → `logistics` | اختیاری/سناریومحور | زمینهٔ تحویل | support.md §3 | متوسط | — |
| E-160 | `support` → `payments` | اختیاری/سناریومحور | زمینهٔ تراکنش/بازپرداخت | support.md §3 | متوسط | — |
| E-161 | `support` → `settlements` | اختیاری/سناریومحور | زمینهٔ مغایرت/تعهد و ارجاع نتیجه | support.md §3؛ settlements.md §4.8 | بالا | زوج دوطرفه |
| E-162 | `support` → `reviews` | اختیاری/سناریومحور | ارجاع اعتراض به محتوای نظر | support.md §3 | بالا | — |
| E-163 | `support` → `verification` | اختیاری/سناریومحور | ارجاع اعتراض رسمی به احراز | support.md §3 | بالا | — |
| E-164 | `support` → `media_assets` | الزامی دامنه‌ای/قراردادی | پیوست‌های پرونده | support.md §2،§3 | بالا | — |
| E-165 | `support` → `notifications` | زیرساخت مشترک | نیاز اعلان پرونده | support.md §3 | بالا | — |
| E-166 | `support` → `audit` | زیرساخت مشترک | رخدادهای حساس؛ تاریخچه‌ها جایگزین هم نیستند | support.md §3 | بالا | — |
| E-167 | `audit` → `accounts` | اختیاری/سناریومحور | ارجاع به شناسهٔ پایدار عامل (بدون FK) | audit.md §5 | بالا | — |

### ۵.۱. روابط دربارهٔ لایهٔ API/Composition (گره غیرماژولی)

لایهٔ API/Composition (D-051) ماژول نیست و در جدول بالا نیامده؛ اما اسناد وابستگی‌هایی را به آن نسبت می‌دهند. این روابط جدا ثبت می‌شوند:

| مبدأ | مقصد | نوع | شواهد | اطمینان |
|---|---|---|---|---|
| لایهٔ Composition | `pricing` | الزامی | pricing.md مصرف‌کنندگان | بالا |
| لایهٔ Composition | `platform_promotions` | الزامی | platform_promotions.md؛ ARCH_SEQ §۵ | بالا |
| لایهٔ Composition | `advertising` | الزامی | advertising.md ارتباط؛ ARCH_SEQ §۵ | بالا |
| لایهٔ Composition | `search` | الزامی (مصرف نتایج و ترکیب با داده نمایش) | ARCH_SEQ §۶.۴ | بالا |
| لایهٔ Composition | `catalog`، `inventory`، `commerce` | سناریومحور (شرط عرضه: اتصال Business Item به محصول تأییدشدهٔ Catalog) | inventory.md تصمیمات؛ catalog.md تصمیمات | متوسط |

## ۶. روابط صریحاً ممنوع یا مستقل‌شده در اسناد (Non-dependency) [RV]

این موارد، مرزهای تأییدشدهٔ «بدون وابستگی» هستند و باید در گراف نهایی حفظ شوند:

| مبدأ ↛ مقصد | قاعدهٔ مستند | شواهد |
|---|---|---|
| `store_promotion` و `platform_promotions` ↛ `pricing` | ماژول‌های تخفیف برای اجرای قواعد خود به pricing وابسته نمی‌شوند (جلوگیری از چرخه) | pricing.md مرزبندی؛ ARCH_SEQ §۶.۳ |
| `pos` ↛ `payments`، `returns`، `platform_accounting` | پرداخت حضوری و مرجوعی حضوری در POS؛ اتصال به payments فقط با تصمیم و قرارداد جدا (D-044) | pos.md مرز؛ returns.md §۶ |
| `payments` ↛ چرخهٔ سفارش و موجودی | payments مستقل از چرخهٔ سفارش و تغییردهندهٔ داده سفارش/موجودی نیست | payments.md مالکیت؛ ARCH_SEQ §۵ |
| `search` ↛ تغییر موجودی/رزرو | فقط داده مشتق؛ منبع حقیقت نیست | search.md §۳.۶ |
| `audit` ↛ FK به جداول ماژول‌های مبدأ؛ Event Bus/Outbox عمومی نیست | ارجاع تاریخی با نوع+شناسه | audit.md §۳،§۵ |
| `common` ↛ ماژول‌های دامنه‌ای و ابزارهای مکانی | ابزار مکانی در `geo` است | common.md §۴،§۵ |
| `geo` ↛ مصرف‌کنندگان؛ مصرف‌کنندگان ↛ جداول داخلی geo | ارتباط فقط از طریق قرارداد | geo.md §۷ |
| `verification` ↛ تغییر مستقیم داده stores/logistics | اثر عملیاتی را ماژول مالک اعمال می‌کند | verification.md §۹ |
| `logistics` ↛ دفترچه نشانی فعلی accounts | مقصد از داده سفارش | accounts.md تصمیم دفترچه نشانی |
| `stores` ↛ مالک هویت محصول؛ `accounts` ↛ خواندن داخلیات stores | حذف وابستگی‌های نسخهٔ قدیمی | catalog.md §۴؛ accounts.md |
| `media_assets` ↛ رابطهٔ معنایی با موجودیت‌ها | پیوند معنایی نزد مصرف‌کننده | media_assets.md اصل مالکیت |
| `b2b` ↛ نگهداری وضعیت سفارش یا نسخهٔ مرجع Offer/قیمت | b2b فقط تصمیم صلاحیت می‌دهد | b2b.md اصول |
| `catalog` ↛ ادغام گردش‌کار با `verification` | بازبینی کیفیت محصول ≠ احراز هویت/صلاحیت | catalog.md §۲.۹؛ reviews.md §۵ |
| `platform_accounting` ↛ تغییر یا وابستگی به جداول خصوصی ماژول‌های مبدأ | دریافت فقط از طریق قرارداد | platform_accounting.md §۴ |
| `settlements`، `logistics` ↛ دفترکل/اجرای پرداخت | مالکیت جدا | settlements.md؛ logistics.md §۲ |
| `organizations` ↛ سیاست دسترسی سطح منبع | ماژول مصرف‌کننده آن را ارزیابی می‌کند | organizations.md |

## ۷. مقایسه با جدول فرضیهٔ `ARCHITECTURE_DESIGN_SEQUENCE.md` §۵

جدول §۵ خود فرضیهٔ کاری است. نتیجهٔ تطبیق با اسناد ماژولی:

**الف) تأییدشده در اسناد ماژولی (بخش عمدهٔ جدول):** وابستگی‌های `organizations→accounts`، `verification→accounts/organizations`، `stores→organizations`، `catalog→measurement`، `pricing→commerce/store_promotion/platform_promotions`، `store_promotion→commerce`، `platform_promotions→catalog/commerce`، `b2b→organizations/verification/commerce/pricing`، `cart→commerce/pricing`، `orders→commerce/pricing`، `returns→orders`، `logistics→orders/geo`، `reviews→accounts`، `support→accounts`، `pos→inventory/pricing/organizations`؛ همچنین استقلال `measurement`، `geo`، `media_assets`، `notifications`، `audit`، `common`.

**ب) رابطه‌هایی که در اسناد ماژولی هست و در جدول نیست [RV]:**

| رابطه | شواهد |
|---|---|
| `b2b → stores` (داده صنف) | b2b.md صنف؛ stores.md §۲ |
| `logistics → stores` (نقاط جمع‌آوری/تحویل) | logistics.md §۲؛ stores.md §۶ |
| `commerce → inventory` (دسترس‌پذیری) | commerce.md؛ inventory.md |
| `orders → accounts / organizations / stores / catalog / measurement / b2b` | orders.md ارتباطات؛ b2b.md |
| `cart → catalog / inventory / b2b` | cart.md ارتباطات |
| `search → pricing / inventory / b2b / advertising / reviews` | search.md §۲–۳ |
| `settlements → returns / commerce / b2b / support / store_promotion / platform_promotions` | settlements.md §۴؛ promotion docs |
| `returns → media_assets / logistics / inventory` | returns.md §۷ |
| `platform_accounting → advertising / platform_promotions / returns / orders` | platform_accounting.md §۴ |
| `pos → measurement` | pos.md؛ measurement.md §۴ |
| `advertising → catalog / stores`، `accounts → geo` | advertising.md؛ accounts.md |

**پ) رابطه‌هایی که در جدول هست و در اسناد ماژولی پشتیبانی کامل ندارد:**

| رابطه در جدول | وضعیت در اسناد ماژولی |
|---|---|
| `inventory → catalog` «الزامی» | اسناد: اختیاری؛ فقط عرضه در Marketplace مستلزم اتصال است (inventory.md؛ catalog.md؛ D-050) |
| `cart → store_promotion / platform_promotions` | cart.md تخفیف را از مسیر `pricing` می‌گیرد |
| `commerce → organizations` | در commerce.md ذکر نشده |
| `returns → support` (اختلاف‌ها) | returns.md: شکایت عمومی فقط ارجاع به ماژول مربوط |
| `logistics → inventory` (جمع‌آوری) | فقط از جدول؛ قرارداد صریح در logistics.md نیست |
| `pos → audit` | pos.md آن را می‌آورد، اما audit.md و D-049 سوابق داخلی POS را از Audit پلتفرم خارج کرده‌اند (M2-07) |

**ت) اختلاف جهت یا شیوهٔ ارتباط:** `cart → orders` در cart.md در برابر «orders ورودی را از cart می‌گیرد» در جدول؛ `search → advertising` در search.md در برابر ابهام advertising.md.

اصلاح جدول §۵ خارج از این مأموریت است و فقط به‌عنوان ورودی `AUDIT-06` ثبت می‌شود.

## ۸. زوج‌های دوطرفه و ابهام جهت

در جدول روابط، هفت زوج دوطرفهٔ دامنه‌ای دیده می‌شود. هیچ‌کدام در این مرحله «چرخهٔ معماری» تلقی نمی‌شود؛ بسیاری به‌صورت عمدی و با معنای متفاوت در دو جهت توصیف شده‌اند (مثلاً «مجوز اجرا» در یک جهت و «نتیجه» در جهت دیگر). بررسی چرخه‌ها در `AUDIT-07` انجام می‌شود.

| زوج | معنای هر جهت [RV] | وضعیت مستند | رابطه‌ها |
|---|---|---|---|
| `orders ↔ logistics` | orders نتیجهٔ تحویل را نیاز دارد؛ logistics مجوز اجرای تحویل/اقلام قابل تحویل را | هر دو سند هر دو جهت را می‌آورند؛ سازوکار (رویداد/فراخوانی) باز | E-086 / E-139 |
| `orders ↔ payments` | orders وضعیت و مرجع پرداخت را نیاز دارد؛ payments فقط مرجع سفارش را نگه می‌دارد | payments.md «مستقل از چرخهٔ سفارش»؛ جهت دوم صرفاً ارجاع | E-085 / E-093 |
| `orders ↔ returns` | returns سفارش و اقلام را نیاز دارد؛ orders فقط خلاصهٔ وضعیت مرجوعی را نمایش می‌دهد | جهت orders→returns اختیاری و نمایشی | E-109 / E-087 |
| `commerce ↔ pricing` | commerce به قیمت‌ها از طریق شناسه ارجاع می‌دهد؛ pricing شرایط عرضه را نیاز دارد | هر دو سند همین را می‌گویند؛ مرز مالکیت قیمت روشن است | E-046 / E-049 |
| `organizations ↔ verification` | verification سازمان و عضویت را نیاز دارد؛ organizations نتیجهٔ احراز را دریافت می‌کند | سازوکار دریافت نتیجه باز | E-009 / E-005 |
| `stores ↔ verification` | stores نتیجهٔ صلاحیت را اعمال می‌کند؛ verification برای تغییر صنف زمینهٔ فروشگاه را نیاز دارد | جهت verification→stores متوسط | E-016 / E-011 |
| `settlements ↔ support` | settlements نتیجهٔ رسیدگی به اختلاف را نیاز دارد؛ support زمینهٔ مغایرت/تعهد را | هر دو سند آن را آورده‌اند | E-102 / E-161 |

**ابهام جهت (غیرزوج):**

| مورد | ابهام |
|---|---|
| `cart` و `orders` | cart.md: cart درخواست Checkout را به orders می‌فرستد (E-072). جدول §۵: «orders ورودی را از cart دریافت می‌کند» (E-078 به‌صورت فرضیه). یک رابطهٔ داده‌ای است؛ جهت فراخوانی در `AUDIT-05` تعیین شود |
| `search` و `advertising` | search.md صراحتاً می‌گوید search نتایج حمایت‌شده را ترکیب می‌کند (E-035). advertising.md فقط به «نمایش نتایج حمایت‌شده» اشاره می‌کند |
| `catalog` و `inventory` | پیشنهاد افزودن Business Item به Catalog عمومی دو ماژول را درگیر می‌کند؛ مبدأ ارسال درخواست و داده‌های مبادله‌شده نامشخص است (E-119 / E-025 فرضیه) |
| `accounts` و `cart` | ادغام سبد مهمان پس از ورود: accounts.md محل ادغام را باز می‌داند؛ cart.md خود cart را وابسته به accounts می‌نویسد (E-066) |

## ۹. یافته‌های مهم

### D3-01 — مجموعهٔ وابستگی Business Management Suite شامل ماژول‌های سمت Marketplace است

- **نوع:** Risk · **شدت:** Medium · **اطمینان:** متوسط · **نیاز به تصمیم مالک:** بله (در `AUDIT-04/08`)
- **شواهد [RV]:** `pos → pricing` (E-122؛ الزامی) و `pos → store_promotion` (E-123)؛ `pricing → commerce` (E-049) و `store_promotion → commerce` (E-052) هر دو الزامی؛ `inventory → catalog` (E-119) اختیاری. D-031 و D-035 تعیین کرده‌اند Suite (شامل `pricing` و `store_promotion`) بدون عضویت در Marketplace قابل استفاده است. `commerce.md` مالک «پیشنهاد فروش (Offer)» فروشنده است و `store_promotion.md` و `pricing.md` برای اقلام مشمول/شرایط به Offer ارجاع می‌دهند.
- **تحلیل [RA]:** اگر فروش حضوری هنگام محاسبهٔ قیمت و تخفیف به Offer نیاز داشته باشد، استفادهٔ مستقل از Suite عملاً شامل `commerce` (و شاید `catalog`) می‌شود. این با روح استقلال (D-031/D-035) تنش دارد؛ اما اسناد مشخص نکرده‌اند که برای کانال حضوری مرجع «اقلام مشمول» Offer است یا Business Item. بنابراین نتیجه‌گیری قطعی نمی‌شود. موضوع با M2-04 و با پرسش مجموعهٔ وابستگی Suite در دفتر پیگیری (F-010) مرتبط است.
- **پرسش برای مالک:** برای کانال حضوری، مرجع «کالای مشمول» قیمت و تخفیف چیست و آیا استفادهٔ Suite بدون Marketplace باید بدون وجود Offer ممکن باشد؟
- **مرحلهٔ بررسی:** `AUDIT-04` (سناریوی فروش حضوری)، `AUDIT-08` (استقلال).

### D3-02 — پنج وابستگی که مصرف‌کنندهٔ مستند دارد اما ارائه‌دهنده‌اش نامبرده نشده است

- **نوع:** Design Gap · **اطمینان:** متوسط تا بالا · **نیاز به تصمیم مالک:** بله
- **شواهد [RV]:** در جدول روابط بخش ۵ همین گزارش هیچ ردیفی نمایندهٔ این پنج «ارائه‌دهندهٔ گمشده» نیست؛ اما در اسناد، مصرف‌کنندگان وجود دارند:

| # | قابلیتی که مصرف‌کننده نیاز دارد | مصرف‌کنندگان مستند | ارائه‌دهنده در اسناد | ارجاع به مراحل قبل |
|---|---|---|---|---|
| ۱ | برآورد/قیمت هزینهٔ ارسال برای مشتری | `cart`، `pricing`، `orders` (Snapshot)، `returns` (مبلغ بازپرداخت) | هیچ سندی ادعا نمی‌کند؛ هر سند به طراحی تفصیلی یا ماژول دیگر ارجاع می‌دهد | M2-01 (High) |
| ۲ | قواعد کمیسیون/کارمزد/کسورات پلتفرم | `settlements` (§۷،§۱۰.۶)، D-007(3) | تعیین نشده | A1-06 |
| ۳ | نگاشت Offer ↔ Business Item (کالای پشتوانهٔ Offer) | `commerce`، `cart`، `orders`، `search` | نامشخص؛ `inventory` و `commerce` هیچ‌کدام صریحاً ادعا نمی‌کنند | M2-04 |
| ۴ | «وضعیت اتصال/مجوز فروش اینترنتی» کسب‌وکار | `advertising`، `commerce`، `stores`، `store_promotion`، `pos`/`inventory` (حالت اتصال اختیاری) | تعیین نشده | M2-02 |
| ۵ | هویت/مجوز سراسری کارکنان پلتفرم | `platform_promotions`، `advertising`، `support`، `audit`، `catalog`، `verification` (به‌صورت ماژولی) | `accounts.md` به «مدل امنیت و مدیریت پلتفرم» ارجاع می‌دهد که تعریف نشده است | M2-03 |

- **تحلیل [RA]:** نبود ارائه‌دهنده به معنی نبود نیاز نیست؛ هر پنج مورد قبلاً در گزارش مرحلهٔ دوم به‌عنوان خلأ ثبت شده بودند. حاصل `AUDIT-03` این است که از منظر نقشهٔ وابستگی، مصرف‌کنندگان موجودند و ارائه‌دهنده حذف است؛ در `AUDIT-06` این‌ها «یال‌های بدون مقصد» می‌شوند. هیچ مالک یا راه‌حلی در این مرحله پیشنهاد نمی‌شود.
- **مرحله:** `AUDIT-04`، `AUDIT-05` (مرحلهٔ ۱ برای مورد ۱ مرجع است). **پرسش برای مالک:** آیا انتظار دارید تعیین مالک این پنج مورد در `AUDIT-05` انجام شود یا نیاز به تصمیم جداگانه پیش از آن است؟

### D3-03 — گره‌های پرارتباط

- **نوع:** Risk (مشاهده) · **شدت:** Medium · **اطمینان:** بالا برای شمارش؛ متوسط برای پیامد
- **شواهد [RV]:** وابستگی خروجی دامنه‌ای: `orders` (12 ماژول)، `settlements` (10), `search` (9), `support` (9), `cart` (7), `pos` (7 ). وابستگی ورودی: `accounts` (14), `stores` (10), `organizations` (9), `commerce` (9), `catalog` (8), `orders` (8).
- **تحلیل [RA]:** `orders` بیشترین وابستگی خروجی را دارد و هشت ماژول نیز از آن مصرف می‌کنند. بخشی از این انتظار می‌رود، زیرا Snapshot سفارش داده را از ماژول‌های مبدأ می‌گیرد و orders مالک تعهدات ثبت‌شده است. با این حال، این یعنی تغییر در بسیاری از قراردادها مستقیماً روی orders اثر می‌گذارد و هماهنگی ثبت سفارش (A1-05) مسئله‌ای مرتبط است. این یافته مشکل را اثبات نمی‌کند؛ فقط نقطه‌ای را برای `AUDIT-05/07` علامت می‌زند.
- **مرحله:** `AUDIT-05`، `AUDIT-07`.

### D3-04 — کاندیدهای چرخه (زوج‌های دوطرفه)

- **نوع:** Risk · **شدت:** Medium · **اطمینان:** متوسط
- هفت زوج دوطرفه و چهار ابهام جهت در بخش ۸ فهرست شده‌اند. اسناد خود برای دو مورد قاعدهٔ ضدچرخه دارند (`pricing`↛promotions در جهت معکوس؛ `payments` مستقل از چرخهٔ سفارش). برای بقیه (به‌ویژه `orders↔logistics`، `orders↔payments`، `commerce↔pricing`) سازوکار جلوگیری از وابستگی چرخه‌ای (رویداد، شناسهٔ مرجع، یا فراخوانی یک‌طرفه) هنوز تعیین نشده است.
- **مرحله:** `AUDIT-05` و `AUDIT-07`.

### D3-05 — روابط مستندشده فقط از یک سمت

- **نوع:** Design Gap (مستندسازی) · **شدت:** Low · **اطمینان:** بالا
- **شواهد [RV]:** `geo.md` §۷ مصرف توسط `organizations` و `orders` را می‌گوید، ولی `organizations.md` و `orders.md` آن را نمی‌آورند (E-006 و E-088). `notifications.md` §۵ ناشر بودن `logistics`، `advertising`، `b2b` و `settlements` را می‌آورد، اما سند هیچ‌کدام از این چهار ماژول `notifications` را ذکر نمی‌کند (E-146 ،E-042 ،E-065 ،E-107). `settlements`→`advertising` فقط در advertising.md آمده (E-106).
- **پیشنهاد [RP]:** در `AUDIT-05` تأیید دوطرفه شود؛ تغییر سند اکنون پیشنهاد نمی‌شود.

### D3-06 — لایهٔ API/Composition وابستگی دارد اما گره ماژولی ندارد

- **نوع:** Design Gap · **شدت:** Medium · **اطمینان:** متوسط
- **شواهد [RV]:** بخش ۵.۱: `pricing.md`، `platform_promotions.md`، `advertising.md`، `inventory.md` و `ARCHITECTURE_DESIGN_SEQUENCE.md` §۶.۴ از وابستگی لایهٔ Composition به این ماژول‌ها سخن می‌گویند. D-051 این لایه را تأیید و محل و قراردادهایش را باز گذاشته است.
- **تحلیل [RA]:** در گراف `AUDIT-06` این روابط نمی‌توانند به یک ماژول نسبت داده شوند؛ باید یا گره جداگانه‌ای تعریف شود یا تصمیم شود این روابط در کدام لایه نمایش داده می‌شوند. تصمیمی پیشنهاد نمی‌شود.
- **پرسش برای مالک:** برای `AUDIT-06`، لایهٔ Composition به‌صورت گره مستقل در گراف نمایش داده شود؟

## ۱۰. وضعیت موارد «در انتظار AUDIT-03» دفتر پیگیری

(طبق خوانش `FOLLOW_UP_REGISTER.md` در ابتدای این مرحله.)

| مورد | شواهد جدید از AUDIT-03 | وضعیت |
|---|---|---|
| A1-05 / M2-06 (هماهنگی ثبت سفارش و رزرو) | `cart → inventory` E-070 (رزرو «در صورت تصویب») در برابر inventory.md (cart بدون رزرو)؛ `orders → inventory` E-084 الزامی. اختلاف مستنداتی **هنوز موجود** است. گردش‌کار ثبت سفارش `orders` را با ۱۲ وابستگی دامنه‌ای در مرکز می‌گذارد (D3-03) | باز؛ ادامه در `AUDIT-04/05` |
| A1-06 / M2-01 (هزینهٔ ارسال و کارمزد) | هیچ یالی به ارائه‌دهنده وجود ندارد (D3-02 #۱–۲) | باز؛ ادامه در `AUDIT-05` |
| M2-04 (نگاشت Offer↔Business Item) | یال‌های `commerce→inventory` (دسترس‌پذیری) و `inventory→catalog` موجودند؛ یال نگاشت هویت وجود ندارد (D3-02 #۳) | باز |
| F-010 (مجموعهٔ وابستگی Suite) | D3-01 | باز؛ شواهد افزوده شد |
| M2-02 / M2-03 | D3-02 #۴–۵ | باز |
| M2-07 (عبارت Audit در `pos.md`) | `pos → audit` E-128 هنوز در pos.md است و audit.md/D-049 سوابق داخلی POS را از Audit پلتفرم خارج کرده‌اند | ناهماهنگی مستنداتی **هنوز موجود** |

## ۱۱. موارد ارجاع‌شده به مراحل بعد

- **`AUDIT-04`:** سناریوهای پیشنهادی ورودی: ثبت سفارش چندفروشگاهی تا تحویل، مرجوعی و بازپرداخت، تسویه پیک و فروشنده، فروش حضوری آفلاین و همگام‌سازی، خرید مستقیم B2B، ثبت‌نام و مجوزدهی کسب‌وکار (با D3-01 و D3-02).
- **`AUDIT-05`:** جهت فراخوانی و نوع ارتباط برای زوج‌های بخش ۸؛ ارائه‌دهندهٔ پنج مورد D3-02؛ تأیید دوطرفهٔ D3-05.
- **`AUDIT-06/07`:** گراف و چرخه‌ها؛ سرنوشت گرهٔ Composition؛ نمایش یال‌های H.
- **`AUDIT-08/09`:** استقلال Suite با توجه به D3-01.
- **`AUDIT-11`:** هیچ‌کدام از روابط به‌عنوان «MVP» یا «غیر MVP» برچسب نخورد.

## ۱۲. تصمیمات و پرسش‌های نیازمند نظر مالک

| # | پرسش | پیامد |
|---|---|---|
| ۱ | آیا قاعدهٔ جهت «A به داده/قابلیت B نیاز دارد» پذیرفته است؟ | تغییر آن جهت همهٔ ردیف‌ها را تغییر می‌دهد |
| ۲ | مرجع «کالای مشمول» تخفیف/قیمت در کانال حضوری چیست و آیا Suite باید بدون Offer کار کند؟ (D3-01) | تعیین‌کنندهٔ مجموعهٔ وابستگی Suite |
| ۳ | تعیین مالک پنج «ارائه‌دهندهٔ بدون مالک» در `AUDIT-05` انجام شود یا جدا؟ (D3-02) | زمان‌بندی مراحل بعد |
| ۴ | لایهٔ Composition در گراف گره مستقل باشد؟ (D3-06) | شکل گراف |
| ۵ | یال‌های «فرضیه (H)» در گراف نهایی با علامت مجزا وارد شوند؟ | وضوح گراف |
| ۶ | **تعیین تکلیف‌شده:** نام فایل این مرحله مطابق README مخزن `03-inter-module-dependencies-review.md` است؛ پیشنهاد `04-…` در متن مأموریت مبنای نام‌گذاری قرار نگرفت. | بسته‌شده؛ صرفاً اصلاح نام‌گذاری |
| ۷ | ثبت گزارش‌ها در GitHub: هنوز ممکن نیست مگر اینکه دسترسی نوشتن فراهم شود یا مالک آن را ثبت کند | گزارش‌های جدید هم محلی می‌مانند |

## ۱۳. محدودیت‌های بررسی

- روابط از اسناد استخراج شده‌اند و طراحی قرارداد، رویداد یا تراکنش در این مرحله انجام نشده است. رابطهٔ «الزامی» به معنی الزام به import یا فراخوانی هم‌زمان نیست.
- سندی که رابطه‌ای را ذکر نکرده، نبود آن رابطه را ثابت نمی‌کند؛ ردیف‌های «یک‌سویه» و «فرضیه» همین‌گونه‌اند.
- ۲۹ سند ماژولی در این مرحله خوانده شد، اما برخی بخش‌ها کوتاه‌اند و روابط را ضمنی می‌گویند؛ این موارد با اطمینان متوسط ثبت شده‌اند.
- اسناد `IMPLEMENTATION_SEQUENCE.md`، `USER_JOURNEY_AND_MODULE_MAPPING.md`، `FINANCIAL_ARCHITECTURE.md` و `LOGISTICS_MODEL.md` در این مرحله دوباره خوانده نشدند. اسناد آتی `future/` خوانده نشدند.
- `DECISIONS.md` در همین جلسه خوانده شده، اما در این مرحله دوباره باز نشد؛ شمارهٔ تصمیم‌های ذکرشده از همان خوانش است.
- مخازن قدیمی و کد بررسی نشدند؛ هیچ تست یا اجرایی انجام نشد.
- شمارش‌ها (مثلاً «۱۲ وابستگی خروجی orders») از جدول بخش ۵ همین گزارش به‌دست آمده و به قاعدهٔ جهت و تفکیک «الزامی/اختیاری» وابسته‌اند.

## ۱۴. میزان اطمینان

| بخش | اطمینان |
|---|---|
| روابط نوع الزامی که در سند مبدأ و مقصد هر دو آمده‌اند | بالا |
| روابط یک‌سویه یا ضمنی | متوسط |
| روابط فرضیه | پایین |
| D3-01 | متوسط |
| D3-02 | متوسط تا بالا |
| D3-03، D3-05 | بالا برای شمارش |
| D3-04، D3-06 | متوسط |

## ۱۵. تأییدیه

- در مرحلهٔ بازبینی Claude فقط خواندن انجام شد و او هیچ سند رسمی یا فایل GitHub را تغییر نداد.
- این نسخه از گزارش، پس از دریافت و بررسی اولیه، توسط مالک پروژه/دستیار در مسیر گزارش‌های بازبینی GitHub ثبت شده است؛ ثبت آن به‌معنای تصویب یافته‌ها یا تغییر اسناد رسمی نیست.
- هیچ تصمیم معماری تصویب‌شده تلقی نشده و ترتیب رسمی مراحل ممیزی تغییر نکرده است.
- مرحلهٔ بعد (`AUDIT-04`) آغاز نشده است و فقط با تأیید صریح مالک شروع می‌شود.

*پایان گزارش AUDIT-03.*
