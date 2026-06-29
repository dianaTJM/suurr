---
name: telegram-airdrop-farming
description: "Automate Telegram miniApp airdrop farming with Pyrogram — session creation, button clicking, daily cron."
version: 1.0.0
author: Hermes Agent
platforms: [linux, android (termux)]
prerequisites:
  commands: [python3, pip]
  packages: [pyrogram, tgcrypto]
  accounts: Telegram account with API ID/Hash from my.telegram.org
metadata:
  hermes:
    tags: [telegram, pyrogram, automation, airdrop, farming, miniapp]
    homepage: local-skill
---

# Telegram Airdrop Farming Automation

Automate daily check-ins, button clicks, and reward claims for Telegram miniApp airdrops using Pyrogram user sessions (NOT bot API).

## Prerequisites

1. **API ID & Hash** — from https://my.telegram.org
2. **Telegram app installed** — to receive OTP during login
3. **pyrogram + tgcrypto** — `pip install pyrogram tgcrypto`

## Session Creation

**Self-service script** — user runs this themselves in Termux:

```python
#!/usr/bin/env python3
"""create_session.py — run in Termux"""
from pyrogram import Client

API_ID = YOUR_API_ID      # e.g. 34642126
API_HASH = "YOUR_HASH"    # e.g. "e8008cf4412c39df3bf76c2abb6c0387"

phone = input("Phone (format +628xxxxxxxxx): ").strip()

client = Client(
    "my_session",         # session file name
    api_id=API_ID,
    api_hash=API_HASH,
    phone_number=phone
)
print("Mengirim OTP...")
client.connect()
sent = client.send_code(phone)
print(f"✅ OTP dikirim ke {phone}")

code = input("Masukkan OTP: ").strip()
client.sign_in(phone, sent.phone_code_hash, code)
print("✅ LOGIN BERHASIL!")
```

Run: `python3 create_session.py`

### Common Issues

| Error | Cause | Fix |
|-------|-------|-----|
| `406 PHONE_NUMBER_INVALID` | Wrong phone format | Use `+62` prefix, no spaces |
| `400 PHONE_CODE_EXPIRED` | OTP took too long (>60s) | Run send_code + sign_in in ONE python process |
| `400 PHONE_CODE_INVALID` | Wrong OTP entered | Request new OTP |

### Session File Location

Session saved as `my_session.session` in same directory as script.

## Automation Script Template

```python
#!/usr/bin/env python3
"""farm_bot.py — daily airdrop automation"""
from pyrogram import Client
import time

SESSION = "my_session"
BOT_USERNAME = "YourBotUsername"

app = Client(SESSION)

def farm():
    app.connect()
    
    # Step 1: Open bot
    app.send_message(BOT_USERNAME, "/start")
    time.sleep(2)
    
    # Step 2: Navigate to reward menu
    app.send_message(BOT_USERNAME, "/reward")
    time.sleep(2)
    
    # Step 3: Read messages to find inline buttons
    # Use app.get_messages(chat_id, limit=5)
    
    # Step 4: Click button via callback
    # app.callback_answer(callback_data)
    
    app.disconnect()

if __name__ == "__main__":
    farm()
```

## Button Clicking

When bot uses inline keyboards:

```python
# Get messages from bot chat
messages = app.get_messages(chat_id, limit=10)

for msg in messages:
    if msg.reply_markup and msg.reply_markup.inline_keyboard:
        for row in msg.reply_markup.inline_keyboard:
            for btn in row:
                if "check in" in btn.text.lower():
                    # Click the button
                    app.callback_answer(btn.callback_data)
                    print(f"Clicked: {btn.text}")
```

## Cron Setup (Hermes)

```bash
# Daily at 9 AM
0 9 * * * cd /path/to && python3 farm_bot.py >> farm.log 2>&1
```

Or via Hermes cronjob tool:
```
name: daily-airdrop-farm
prompt: Run farm_bot.py daily check-in
schedule: "0 9 * * *"
script: farm_bot.py
workdir: /path/to
```

## User Preferences (from Khairaa)

- User prefers **self-service scripts** — create the .py file, let them run it in Termux themselves
- User runs on **Android Termux** — no background daemon, use cron or manual trigger
- **1 account** — no proxy needed
- Delay 2-5 seconds between actions to avoid spam detection
- Session file: `everything_trade_session.session`

## Reference: Known Airdrop Bots

| Bot | Commands | Button Text |
|-----|----------|-------------|
| @EverythingTradeOfficial_bot | /start, /checkin | "Check in now to get 10 $E Reward" |

## Files Created (This Session)

- `create_session.py` — session login script
- `farm_everything_trade.py` — automation script
- `farm_simple.py` — simplified fallback
- `everything_trade_session.session` — Pyrogram session file

## Troubleshooting

- **Bot doesn't respond to /checkin**: Try navigating via bot menu first, or bot may require button click instead of text command
- **Can't find button callback_data**: Screenshot bot menu and inspect manually, or use `@BotFather` to see bot commands
- **Session expired**: Delete `.session` file and re-run `create_session.py`
