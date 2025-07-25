<h1 align="center">🚀 V2RayHub Telegram Bot</h1>
<p align="center">
  A fully asynchronous Telegram bot for managing and selling V2Ray / VLESS / Trojan / Shadowsocks proxies with automated plans, expiry, traffic tracking, and beautiful QR + config generation.
</p>
<p align="center">
  <b>ربات تلگرام برای فروش و مدیریت هوشمند سرویس‌های پروکسی با پلن‌های زمان‌دار، ترافیک و تنظیمات خودکار</b>
</p>

<p align="center">
  <a href="https://github.com/Arbabpouri/v2rayhub-telegram-bot"><img src="https://img.shields.io/github/stars/Arbabpouri/v2rayhub-telegram-bot?style=flat-square" /></a>
  <img src="https://img.shields.io/badge/Python-3.11+-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/Telethon-Async--Fast-lightgrey?style=flat-square" />
  <img src="https://img.shields.io/badge/V2Ray-Full%20Protocol%20Support-green?style=flat-square" />
  <img src="https://img.shields.io/github/license/Arbabpouri/v2rayhub-telegram-bot?style=flat-square" />
</p>

---

## 📦 Features | ویژگی‌ها

| 🧩 English | 🌐 فارسی |
|-----------|----------|
| Supports `VMess`, `VLESS`, `Trojan`, and `Shadowsocks` | پشتیبانی از تمام پروتکل‌های رایج V2Ray |
| Plan-based access (Daily / Weekly / Monthly / Custom) | اشتراک‌های زمان‌دار با امکان سفارشی‌سازی |
| Auto-expiry and bandwidth limit tracking | انقضای خودکار پلن و کنترل مصرف حجم |
| User & admin panels via Telegram | پنل اختصاصی برای کاربر و ادمین در تلگرام |
| Config delivery: JSON, Link, QR Code | تحویل تنظیمات به‌صورت لینک، QR و فایل |
| Persian date support (Jalali) | پشتیبانی از تاریخ شمسی (جلالی) |
| PostgreSQL + Redis support | سازگاری با دیتابیس PostgreSQL و کش Redis |
| Based on `Telethon` & `SQLAlchemy` | طراحی با پرفورمنس بالا به کمک Telethon و SQLAlchemy |

---

## 🚀 Quick Start | شروع سریع

### 🔧 Requirements | پیش‌نیازها

- Python 3.11+
- Redis
- Sql (PostgreSQL, MySql, Sqlite)
- یک سرور فعال برای اجرای V2Ray (ترجیحاً لینوکس)

### 🛠 Installation | نصب

```bash
git clone https://github.com/Arbabpouri/v2rayhub-telegram-bot
cd v2rayhub-telegram-bot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
