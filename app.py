import json
import os
from telegram import Update, BotCommand
from telegram.ext import Application, CommandHandler, ContextTypes

# Load blacklist from file
def load_blacklist():
    if os.path.exists("blacklist.json"):
        with open("blacklist.json", "r") as f:
            return json.load(f)
    return []

def save_blacklist(blacklist):
    with open("blacklist.json", "w") as f:
        json.dump(blacklist, f, indent=2)

# Admin user IDs (replace with your numeric Telegram ID)
ADMINS = [8037300335]  # ← CHANGE THIS TO YOUR ACTUAL TELEGRAM ID

# Command: /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome!\n"
        "/check <ID> - Check if ID is blacklisted\n"
        "/add <ID> - Add ID to blacklist (admin only)\n"
        "/remove <ID> - Remove ID from blacklist (admin only)"
    )

# Command: /check <id>
async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /check <FreeFireID>")
        return
    ff_id = context.args[0]
    blacklist = load_blacklist()
    if ff_id in blacklist:
        await update.message.reply_text(f"❌ ID {ff_id} is **BLACKLISTED**.")
    else:
        await update.message.reply_text(f"✅ ID {ff_id} is **NOT** blacklisted.")

# Command: /add <id> (admin only)
async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in ADMINS:
        await update.message.reply_text("⛔ You are not authorized.")
        return
    if not context.args:
        await update.message.reply_text("Usage: /add <FreeFireID>")
        return
    ff_id = context.args[0]
    blacklist = load_blacklist()
    if ff_id in blacklist:
        await update.message.reply_text(f"ℹ️ ID {ff_id} is already blacklisted.")
    else:
        blacklist.append(ff_id)
        save_blacklist(blacklist)
        await update.message.reply_text(f"✅ ID {ff_id} added to blacklist.")

# Command: /remove <id> (admin only)
async def remove(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in ADMINS:
        await update.message.reply_text("⛔ You are not authorized.")
        return
    if not context.args:
        await update.message.reply_text("Usage: /remove <FreeFireID>")
        return
    ff_id = context.args[0]
    blacklist = load_blacklist()
    if ff_id in blacklist:
        blacklist.remove(ff_id)
        save_blacklist(blacklist)
        await update.message.reply_text(f"✅ ID {ff_id} removed from blacklist.")
    else:
        await update.message.reply_text(f"ℹ️ ID {ff_id} was not in blacklist.")

def main():
    # Hardcoded token - NOT SAFE for GitHub!
    token = "8480955083:AAFVIXXvXmbt7irxXTUte3ppItRDwn_0CXA"
    
    # If you want to use environment variable, comment above and uncomment below:
    # token = os.getenv("BOT_TOKEN")
    # if not token:
    #     print("Error: BOT_TOKEN environment variable not set.")
    #     return

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("check", check))
    app.add_handler(CommandHandler("add", add))
    app.add_handler(CommandHandler("remove", remove))

    # Set bot commands
    app.bot.set_my_commands([
        BotCommand("start", "Start the bot"),
        BotCommand("check", "Check if a FreeFire ID is blacklisted"),
        BotCommand("add", "Add an ID to blacklist (admin only)"),
        BotCommand("remove", "Remove an ID from blacklist (admin only)"),
    ])

    print("Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()