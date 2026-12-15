[English](README.md) · 🌐 **فارسی**

# ربات تلگرام V2RayHub

یک ربات تلگرام کاملاً ناهمگام (Asynchronous) با استفاده از Telethon، SQLAlchemy و Redis برای فروش و مدیریت سرویس‌های V2Ray از طریق API پنل مرزبان (Marzban)؛ دارای اعلان خودکار انقضا و مصرف حجم، پرداخت کارت‌به‌کارت، سیستم زیرمجموعه‌گیری، تولید QR Code و پنل مدیریت کامل در تلگرام.

![Python](https://img.shields.io/badge/Python-3.13+-blue?style=flat-square)
![Telethon](https://img.shields.io/badge/Telethon-1.40-lightgrey?style=flat-square)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-red?style=flat-square)
![Redis](https://img.shields.io/badge/Redis-State%20Store-dc382d?style=flat-square)

---

## امکانات

- **اتصال مستقیم به API مرزبان (Marzban)**: ساخت، دریافت اطلاعات، تمدید، تغییر لینک اشتراک و حذف کاربران از طریق `MarzbanClient` با پشتیبانی از تنظیمات پروکسی `VLESS`، `VMess`، `Trojan` و `Shadowsocks` و اینباندهای قابل پیکربندی.
- **فروش پلن‌محور و اکانت تست رایگان**: تعریف پلن‌های فروش با حجم، مدت زمان، محدودیت کاربر و قیمت دلخواه، به‌همراه سرویس تست رایگان با محدودیت زمانی بین درخواست‌ها.
- **مدیریت سرویس توسط کاربر**: مشاهده وضعیت سرویس، تمدید پلن، تغییر نام سرویس، تغییر/لغو لینک اشتراک (Revoke)، حذف سرویس و ساخت QR Code اختصاصی (`qrcode` + `Pillow`).
- **کیف پول و شارژ کارت‌به‌کارت**: ثبت فیش واریزی توسط کاربر و تایید یا رد آن توسط ادمین‌ها در کانال فاکتورها، به‌همراه مشاهده تاریخچه صفحه‌بندی‌شده تراکنش‌ها.
- **سیستم زیرمجموعه‌گیری (Referral)**: لینک دعوت اختصاصی (`?start=<user_id>`) با هدیه ورود برای کاربر جدید (`ENTRY_PRIZE`) و پاداش معرفی (`REFERRAL_BONUS`) پس از اولین واریز تاییدشده.
- **کران‌جاب‌های خودکار (`aiocron`)**:
  - بررسی تاریخ انقضا و ارسال هشدار ۱ روز قبل از انقضا، روز انقضا و ۱، ۳ و ۵ روز پس از انقضا (با حذف خودکار سرویس از مرزبان در روز پنجم).
  - بررسی مصرف حجم و ارسال هشدار هنگام رسیدن به ۸۰٪ و ۱۰۰٪ حجم مصرفی.
- **عضویت اجباری در کانال‌ها**: بررسی عضویت کاربر در کانال‌های تعریف‌شده پیش از استفاده از ربات و حذف خودکار کانال در صورت سلب دسترسی ادمین ربات.
- **پنل مدیریت تلگرامی (`/admin`)**:
  - مشاهده آمار ربات (تعداد کاربران، کانال‌های قفل‌شده، برترین کاربران، آمار فروش و تست‌های روزانه، هفتگی و ماهانه با تاریخ شمسی `jdatetime`).
  - مدیریت ادمین‌ها (افزودن، حذف و مشاهده لیست ادمین‌ها).
  - مدیریت کاربران (بن/آنبن، مشاهده اطلاعات و سرویس‌ها، افزایش یا کاهش موجودی).
  - ارسال و فوروارد پیام به یک کاربر یا همه کاربران.
  - تنظیمات پویا و ذخیره‌شده در دیتابیس (ویرایش متن‌ها، شماره کارت، مبالغ زیرمجموعه‌گیری، تنظیمات اکانت تست، مدیریت پلن‌ها و فعال/غیرفعال‌سازی بخش‌های ربات).

---

## تکنولوژی‌های استفاده‌شده

- **زبان**: Python 3.13+
- **فریم‌ورک تلگرام**: [Telethon](https://github.com/LonamiWebs/Telethon)
- **دیتابیس و مایگریشن**: [SQLAlchemy 2.0](https://www.sqlalchemy.org/) + [Alembic](https://alembic.sqlalchemy.org/) (پیش‌فرض SQLite، قابل تغییر به PostgreSQL)
- **مدیریت وضعیت (State)**: [Redis](https://redis.io/) (`redis-py`) برای مدیریت مراحل گفت‌وگو
- **کلاینت HTTP و اعتبارسنجی**: [HTTPX](https://www.python-httpx.org/) + [Pydantic v2](https://docs.pydantic.dev/)
- **زمان‌بندی تسک‌ها**: [aiocron](https://github.com/gawel/aiocron)
- **ابزارهای جانبی**: `qrcode`، `Pillow`، `jdatetime`، `shortuuid`

---

## ساختار پروژه

```text
v2rayhub-telegram-bot/
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── bot/
    ├── alembic.ini
    ├── main.py                      # نقطه ورود و بررسی‌های اولیه اجرا
    ├── alembic/                     # مایگریشن‌های دیتابیس
    │   ├── env.py
    │   └── versions/
    ├── apis/
    │   └── marzban.py               # کلاینت ناهمگام API پنل مرزبان
    ├── buttons/
    │   ├── commands.py              # دستورات /start و /admin
    │   ├── inline_buttons.py        # دکمه‌های شیشه‌ای و callback data
    │   ├── text_buttons.py          # کیبوردهای متنی منو
    │   └── url_buttons.py           # دکمه‌های لینکی (پشتیبانی، کانال‌ها و ...)
    ├── cronjobs/
    │   └── services_crons.py        # کران‌جاب‌های بررسی انقضا و مصرف حجم
    ├── functions/
    │   ├── check_user.py            # بررسی کاربر و عضویت در کانال‌ها
    │   ├── filters_functions.py     # فیلترهای رویداد Telethon
    │   ├── qrcode_functions.py      # ساخت QR Code با پس‌زمینه سفارشی
    │   └── step_functions.py        # ماشین وضعیت مبتنی بر Redis
    ├── handlers/                    # هندلرهای پیام و دکمه‌های شیشه‌ای
    │   ├── admin_settings_handlers.py
    │   ├── back_handlers.py
    │   ├── bot_settings_handlers.py
    │   ├── bot_stats_handlers.py
    │   ├── cancel_handlers.py
    │   ├── channels_settings.py
    │   ├── check_user_handler.py
    │   ├── deposit_handlers.py
    │   ├── send_message_settings.py
    │   ├── start_menu_handlers.py
    │   ├── users_settings_handlers.py
    │   ├── v2ray_managment_handlers.py
    │   └── v2ray_service_handlers.py
    ├── images/
    │   ├── qrbg.jpg                 # تصویر پس‌زمینه QR Code
    │   └── referral.jpg             # تصویر بنر زیرمجموعه‌گیری
    ├── models/                      # مدل‌های SQLAlchemy ORM
    │   ├── channel_model.py
    │   ├── config_model.py
    │   ├── deposit_model.py
    │   ├── user_model.py
    │   └── v2ray_models.py
    ├── schemas/
    │   └── marzban_schemas.py       # اسکیماهای Pydantic برای API مرزبان
    └── settings/
        ├── client.py                # نمونه کلاینت Telethon
        ├── config.py                # تنظیمات ثابت و قابل تغییر ربات
        ├── database.py              # موتور SQLAlchemy، سشن و داده‌های اولیه
        └── strings.py               # متن‌ها و قالب‌های پیام فارسی
```

---

## راه‌اندازی و نصب

### پیش‌نیازها

- Python 3.13 یا بالاتر
- سرور Redis فعال روی `127.0.0.1:6379` (دیتابیس `0`)
- یک پنل فعال [Marzban](https://github.com/Gozargah/Marzban)
- دریافت `API_ID` و `API_HASH` از [my.telegram.org](https://my.telegram.org) و توکن ربات از [@BotFather](https://t.me/BotFather)

### مراحل نصب

۱. **کلون کردن مخزن**

```bash
git clone https://github.com/Arbabpouri/v2rayhub-telegram-bot.git
cd v2rayhub-telegram-bot
```

۲. **نصب وابستگی‌ها**

با `uv`:

```bash
uv sync
```

یا با `pip` و `venv`:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

۳. **پیکربندی ربات**

فایل `bot/settings/config.py` را با اطلاعات API تلگرام، آیدی ادمین‌ها، آیدی کانال‌ها و مشخصات پنل مرزبان ویرایش کنید (بخش [تنظیمات](#تنظیمات) را ببینید).

۴. **ساخت دیتابیس اولیه**

فایل اجرایی ربات پیش از شروع، وجود `database.db` را داخل پوشه `bot/` بررسی می‌کند. برای ساخت دیتابیس SQLite و جداول، مایگریشن Alembic را از داخل پوشه `bot/` اجرا کنید:

```bash
cd bot
alembic upgrade head
```

---

## تنظیمات

تنظیمات ثابت و مقادیر پیش‌فرض اولیه در فایل `bot/settings/config.py` قرار دارند:

| کلید | توضیح |
|---|---|
| `SESSION_NAME` | نام فایل سشن Telethon (پیش‌فرض: `"v2rayhub"`) |
| `API_ID` | شناسه API تلگرام |
| `API_HASH` | هش API تلگرام |
| `BOT_USERNAME` | نام کاربری ربات بدون `@` |
| `DEFAULT_ADMINS_USER_ID` | مجموعه (set) آیدی عددی ادمین‌های پیش‌فرض |
| `CREATOR_USER_ID` | آیدی عددی سازنده اصلی ربات |
| `FACTORS_CHANNEL_ID` | آیدی کانال یا گروه ارسال فیش‌های واریزی برای تایید |
| `SUPPORT_USERNAME` | نام کاربری پشتیبانی بدون `@` |
| `QUESTION_URL` | لینک سوالات متداول / کانال پیش از پیام به پشتیبانی |
| `MARZBAN_BASE_API_URL` | آدرس پایه API پنل مرزبان (مثلاً `https://panel.example.com/api`) |
| `MARZBAN_USERNAME` | نام کاربری ادمین پنل مرزبان |
| `MARZBAN_PASSWORD` | رمز عبور ادمین پنل مرزبان |
| `INBOUNDS` | لیست نام اینباندهای مرزبان برای ساخت سرویس |
| `REFERRAL_IMAGE_ADDRESS` | مسیر تصویر بنر دعوت دوستان (`./images/referral.jpg`) |
| `BG_QR_PATH` | مسیر تصویر پس‌زمینه QR Code (`./images/qrbg.jpg`) |
| `TEXT_LONG` | حداکثر طول متن‌های قابل ویرایش (`3000`) |
| `SHOW_FACTORS_LIMIT` | تعداد فاکتور در هر صفحه تاریخچه (`5`) |
| `MESSAGE_TO_ADMIN_SLEEP_TIME` | زمان مکث (ثانیه) پیش از نمایش لینک پشتیبانی (`10`) |

مقادیر قابل تغییر در زمان اجرا درون کلاس `ConfigVariableChangable` (ذخیره‌شده در جدول `configs` و قابل ویرایش از طریق `/admin`):

| کلید | توضیح |
|---|---|
| `SUPPORT_CHANNEL_URL` | لینک کانال اعتماد / پشتیبانی |
| `ENTRY_PRIZE` | هدیه موجودی اولیه برای کاربران جدید |
| `REFERRAL_BONUS` | پاداش دعوت‌کننده پس از اولین واریز تاییدشده زیرمجموعه |
| `CARD_INFO` | شماره کارت و نام دارنده حساب برای واریز کارت‌به‌کارت |
| `TEST_V2RAY_VOLUME` | حجم سرویس تست رایگان (گیگابایت) |
| `TEST_V2RAY_DEADLINE` | مدت اعتبار سرویس تست رایگان (روز) |
| `TEST_V2RAY_LIMIT` | فاصله زمانی مجاز (روز) بین درخواست‌های تست |
| `TEST_V2RAY_INBOUND` | اینباند اختصاص‌یافته به سرویس‌های تست |
| `ACTIVE_DEACTIVE_TEST_V2RAY` | فعال یا غیرفعال بودن دریافت تست رایگان |
| `ACTIVE_DEACTIVE_SELL_SERVICE` | فعال یا غیرفعال بودن خرید سرویس |
| `ACTIVE_DEACTIVE_DEPOSIT_CARD` | فعال یا غیرفعال بودن واریز کارت‌به‌کارت |

> **دیتابیس و Redis**: در `bot/settings/database.py` و `bot/alembic.ini` به‌صورت پیش‌فرض از SQLite (`sqlite:///./database.db`) استفاده شده و نمونه آدرس PostgreSQL به‌صورت کامنت موجود است. اتصال Redis در `bot/functions/step_functions.py` روی `127.0.0.1:6379` (دیتابیس `0`) تنظیم شده است.

---

## نحوه اجرا و استفاده

ربات را از داخل پوشه `bot/` اجرا کنید تا مسیرهای نسبی (مانند `database.db` و `./images/...`) به‌درستی خوانده شوند:

```bash
cd bot
python main.py
```

در اولین اجرا، Telethon توکن ربات را برای ساخت فایل سشن دریافت می‌کند. گزارش‌های اجرا در فایل `bot/log.log` ذخیره می‌شوند.

### دستورات ربات

| دستور | دسترسی | توضیح |
|---|---|---|
| `/start` | همه کاربران | باز کردن منوی اصلی (و ثبت معرف در صورت ورود با لینک `?start=<inviter_id>`) |
| `/admin` | فقط ادمین‌ها | ورود به پنل مدیریت ربات در تلگرام |
