import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("8476172333:AAHu0P6DxPknBEH8N268mef9FZGITTvw7fs")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Insta Crack Tool 🔓\nEnter target username:"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text.startswith("@"):
        await update.message.reply_text("🔍 Searching Instagram database...")
        await update.message.reply_text(f"⏳ Cracking password for {text}...")
        await update.message.reply_text(
            "❌ Locked! Invite 15 friends to unlock result.\nYour referral link: t.me/YourBot?start=12345"
        )
    else:
        await update.message.reply_text("⚠️ Please enter a valid username starting with @")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()