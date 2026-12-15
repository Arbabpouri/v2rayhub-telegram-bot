🌐 **English** · [فارسی](README.fa.md)

# V2RayHub Telegram Bot

An asynchronous Telegram bot built with Telethon, SQLAlchemy, and Redis for selling and managing V2Ray proxy services via the Marzban panel API, featuring automated expiry/traffic notifications, card-to-card deposits, referrals, QR code generation, and a full Telegram admin panel.

![Python](https://img.shields.io/badge/Python-3.13+-blue?style=flat-square)
![Telethon](https://img.shields.io/badge/Telethon-1.40-lightgrey?style=flat-square)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-red?style=flat-square)
![Redis](https://img.shields.io/badge/Redis-State%20Store-dc382d?style=flat-square)

---

## Features

- **Marzban API Integration**: Creates, retrieves, modifies, deletes, and revokes subscription URLs for proxy users via `MarzbanClient` (`VLESS`, `VMess`, `Trojan`, and `Shadowsocks` proxy settings with configurable inbounds).
- **Plan-Based Service Sales & Free Test Accounts**: Configurable service plans (volume, duration, user limit, price) and free test accounts with per-user cooldown limits.
- **Self-Service Management**: Users can inspect service status, extend/renew plans, rename services, revoke/regenerate subscription URLs, delete services, and generate branded QR codes (`qrcode` + `Pillow`).
- **Wallet & Card-to-Card Deposits**: Users submit payment receipts for card-to-card transfers; admins approve or reject invoices in a dedicated factors channel, with paginated invoice history.
- **Referral System**: Invite links (`?start=<user_id>`) with configurable entry bonus (`ENTRY_PRIZE`) for new users and referral commission (`REFERRAL_BONUS`) on successful deposits.
- **Automated Cronjobs (`aiocron`)**:
  - Expiration checks sending reminders 1 day before expiry, on expiry, and 1, 3, and 5 days after expiry (auto-deleting expired services from Marzban on day +5).
  - Bandwidth usage checks alerting users at 80% and 100% traffic consumption.
- **Forced Channel Join**: Configurable mandatory Telegram channels checked before users can interact with the bot, with automatic cleanup if the bot loses admin rights.
- **Telegram Admin Panel (`/admin`)**:
  - System statistics (user count, locked channels, top users, daily/weekly/monthly sales & test counts) using Jalali dates (`jdatetime`).
  - Admin management (add, remove, list admins).
  - User management (ban/unban, inspect profile & services, increase/decrease balance).
  - Broadcast & forward messages to individual users or all users.
  - Dynamic runtime settings persisted in the database (texts, card info, referral bonuses, test config parameters, V2Ray plans, and feature toggles).

---

## Tech Stack

- **Language**: Python 3.13+
- **Telegram Framework**: [Telethon](https://github.com/LonamiWebs/Telethon)
- **Database & Migrations**: [SQLAlchemy 2.0](https://www.sqlalchemy.org/) + [Alembic](https://alembic.sqlalchemy.org/) (SQLite by default, PostgreSQL-ready)
- **State Management**: [Redis](https://redis.io/) (`redis-py`) for multi-step conversation states
- **HTTP Client & Validation**: [HTTPX](https://www.python-httpx.org/) + [Pydantic v2](https://docs.pydantic.dev/)
- **Scheduling**: [aiocron](https://github.com/gawel/aiocron)
- **Utilities**: `qrcode`, `Pillow`, `jdatetime`, `shortuuid`

---

## Project Structure

```text
v2rayhub-telegram-bot/
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── bot/
    ├── alembic.ini
    ├── main.py                      # Bot entrypoint & startup checks
    ├── alembic/                     # Database migrations
    │   ├── env.py
    │   └── versions/
    ├── apis/
    │   └── marzban.py               # Async Marzban API client
    ├── buttons/
    │   ├── commands.py              # /start and /admin command constants
    │   ├── inline_buttons.py        # Inline keyboards & callback data
    │   ├── text_buttons.py          # Reply keyboard menus
    │   └── url_buttons.py           # URL buttons (support, channels, etc.)
    ├── cronjobs/
    │   └── services_crons.py        # Expiry & traffic usage background jobs
    ├── functions/
    │   ├── check_user.py            # User & channel membership checks
    │   ├── filters_functions.py     # Telethon event filters
    │   ├── qrcode_functions.py      # QR code generator with background overlay
    │   └── step_functions.py        # Redis-backed multi-step state machine
    ├── handlers/                    # Telethon message & callback handlers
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
    │   ├── qrbg.jpg                 # QR code background template
    │   └── referral.jpg             # Referral banner image
    ├── models/                      # SQLAlchemy ORM models
    │   ├── channel_model.py
    │   ├── config_model.py
    │   ├── deposit_model.py
    │   ├── user_model.py
    │   └── v2ray_models.py
    ├── schemas/
    │   └── marzban_schemas.py       # Pydantic schemas for Marzban API
    └── settings/
        ├── client.py                # Telethon client instance
        ├── config.py                # Static & configurable bot settings
        ├── database.py              # SQLAlchemy engine, session & seed data
        └── strings.py               # Persian UI messages & formatters
```

---

## Getting Started

### Prerequisites

- Python 3.13 or higher
- Redis server running on `127.0.0.1:6379` (db `0`)
- A running [Marzban](https://github.com/Gozargah/Marzban) panel instance
- Telegram `API_ID` and `API_HASH` (from [my.telegram.org](https://my.telegram.org)) and a Bot Token from [@BotFather](https://t.me/BotFather)

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/Arbabpouri/v2rayhub-telegram-bot.git
cd v2rayhub-telegram-bot
```

2. **Install dependencies**

Using `uv`:

```bash
uv sync
```

Or using `pip` and `venv`:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. **Configure the bot**

Edit `bot/settings/config.py` with your Telegram API credentials, admin IDs, channel IDs, and Marzban panel credentials (see [Configuration](#configuration)).

4. **Initialize the database**

The entrypoint checks for `database.db` inside `bot/` before starting. Run Alembic migrations from the `bot/` directory to create the SQLite database and tables:

```bash
cd bot
alembic upgrade head
```

---

## Configuration

Static settings and initial defaults are defined in `bot/settings/config.py`:

| Key | Description |
|---|---|
| `SESSION_NAME` | Telethon session file name (default: `"v2rayhub"`) |
| `API_ID` | Telegram API ID |
| `API_HASH` | Telegram API Hash |
| `BOT_USERNAME` | Bot username without `@` |
| `DEFAULT_ADMINS_USER_ID` | Set of Telegram user IDs seeded as admins |
| `CREATOR_USER_ID` | Primary creator Telegram user ID |
| `FACTORS_CHANNEL_ID` | Channel/group ID where deposit receipts are sent for review |
| `SUPPORT_USERNAME` | Support Telegram username without `@` |
| `QUESTION_URL` | FAQ / channel URL shown before contacting support |
| `MARZBAN_BASE_API_URL` | Base URL of your Marzban API (e.g. `https://panel.example.com/api`) |
| `MARZBAN_USERNAME` | Marzban admin username |
| `MARZBAN_PASSWORD` | Marzban admin password |
| `INBOUNDS` | List of Marzban inbound tags available for services |
| `REFERRAL_IMAGE_ADDRESS` | Path to referral banner image (`./images/referral.jpg`) |
| `BG_QR_PATH` | Path to QR background image (`./images/qrbg.jpg`) |
| `TEXT_LONG` | Maximum length for configurable text fields (`3000`) |
| `SHOW_FACTORS_LIMIT` | Invoices per page in user invoice history (`5`) |
| `MESSAGE_TO_ADMIN_SLEEP_TIME` | Cooldown seconds before confirming support contact (`10`) |

Runtime defaults in `ConfigVariableChangable` (stored in the `configs` table and editable via `/admin`):

| Key | Description |
|---|---|
| `SUPPORT_CHANNEL_URL` | Trust/support channel URL |
| `ENTRY_PRIZE` | Initial balance gifted to new users |
| `REFERRAL_BONUS` | Bonus credited to inviter on referral's first approved deposit |
| `CARD_INFO` | Bank card number and holder name for card-to-card deposits |
| `TEST_V2RAY_VOLUME` | Free test account data volume in GB |
| `TEST_V2RAY_DEADLINE` | Free test account duration in days |
| `TEST_V2RAY_LIMIT` | Cooldown in days between test account requests |
| `TEST_V2RAY_INBOUND` | Inbound tag assigned to test accounts |
| `ACTIVE_DEACTIVE_TEST_V2RAY` | Enable/disable free test accounts |
| `ACTIVE_DEACTIVE_SELL_SERVICE` | Enable/disable service purchases |
| `ACTIVE_DEACTIVE_DEPOSIT_CARD` | Enable/disable card-to-card deposits |

> **Database & Redis**: SQLite (`sqlite:///./database.db`) is configured in `bot/settings/database.py` and `bot/alembic.ini` (with a commented PostgreSQL URL example). Redis connection defaults to `127.0.0.1:6379` (db `0`) in `bot/functions/step_functions.py`.

---

## Usage

Run the bot from inside the `bot/` directory (relative paths such as `database.db` and `./images/...` resolve from `bot/`):

```bash
cd bot
python main.py
```

On first launch, Telethon will prompt for your bot token (or phone number) to create the session file. Runtime logs are written to `bot/log.log`.

### Bot Commands

| Command | Access | Description |
|---|---|---|
| `/start` | All users | Open main menu (and register referral if started with `?start=<inviter_id>`) |
| `/admin` | Admins only | Open the Telegram admin management panel |
