# Free Fire Blacklist Bot

A Telegram bot to manage blacklisted Free Fire IDs. Supports adding, removing, and checking IDs. Admins have full control.

## Features
- `/start` – Show help.
- `/check <id>` – Check if an ID is blacklisted.
- `/add <id>` – Add an ID to the blacklist (admin only).
- `/remove <id>` – Remove an ID from the blacklist (admin only).

## Setup

### 1. Create a Telegram Bot
- Open Telegram and search for **BotFather**.
- Send `/newbot` and follow the instructions.
- Copy the API token you receive.

### 2. Get Your Admin User ID
- Search for **@userinfobot** on Telegram.
- Send `/start` and it will reply with your numeric user ID.
- Replace `123456789` in the `ADMINS` list inside `app.py` with this ID. You can add multiple IDs like `[12345, 67890]`.

### 3. Install Dependencies
Make sure you have Python 3.7+ installed. Then run:
```bash
pip install -r requirements.txt