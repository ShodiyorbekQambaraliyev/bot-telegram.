# file: bot_step2.py
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "7615299121:AAGP5yQZ-QcEunv6p-xtXAX-rpZXNydlrL8"

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salom! Men professional Telegram botman 🤖")

# /help komandasi
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    commands = (
        "/start - Botni ishga tushirish\n"
        "/help - Komandalar ro'yxati\n"
        "/info - Bot haqida ma'lumot"
    )
    await update.message.reply_text(commands)

# /info komandasi
async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bu bot Python va python-telegram-bot kutubxonasi yordamida yaratilgan.")

# Oddiy matnli xabarlar
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Siz yozdingiz: {update.message.text}")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    # Komanda handlerlari
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("info", info))

    # Matn handleri (komanda bo'lmagan matn)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("Bot ishga tushdi...")
    app.run_polling()
