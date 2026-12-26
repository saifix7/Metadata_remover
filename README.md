# 🤖 SAIFIX Metadata Remover Bot

Telegram bot jo photo se saara metadata (AI tag, location, camera info) remove karta hai — ekdum clean photo wapas.

**Made by SAIFIX**

---

## ✨ Features

- 📸 **Photo se metadata remove** — EXIF, GPS location, camera info, AI-generated tags
- 🔒 **Privacy first** — aapki photo kahin save nahi hoti, sirf process hoti hai
- ⚡ **Fast processing** — Pillow se image clean hoti hai
- 🧹 **Clean output** — sirf pixels, koi hidden data nahi
- 📱 **Termux-compatible** — phone pe hi chalta hai, PC ki zaroorat nahi

---

## 📋 Requirements

- Android phone
- Termux (F-Droid se)
- Python 3.10+
- `pyTelegramBotAPI`
- `Pillow`
- `python-dotenv`
- `exiftool` (optional, advanced metadata removal ke liye)

---

## 🚀 Setup (Step by Step)

### 1. Termux install karo
Download from [F-Droid](https://f-droid.org/packages/com.termux/) — **Play Store se nahi**.

### 2. Repo clone karo
```bash
git clone https://github.com/SAIFIX/metadata-bot.git
cd metadata-bot
