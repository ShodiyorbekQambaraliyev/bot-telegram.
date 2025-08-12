from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

TOKEN = "7615299121:AAGP5yQZ-QcEunv6p-xtXAX-rpZXNydlrL8"

# /start - Reply tugmalar
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply_buttons = [
        ["Salom", "Yordam"],
        ["Bot haqida"]
    ]
    markup = ReplyKeyboardMarkup(reply_buttons, resize_keyboard=True)
    await update.message.reply_text("Quyidagi tugmalardan birini tanlang:", reply_markup=markup)

# /inline - Inline tugmalar
async def inline(update: Update, context: ContextTypes.DEFAULT_TYPE):
    inline_buttons = [
        [InlineKeyboardButton("Google", url="https://google.com")],
        [InlineKeyboardButton("Info", callback_data="info_callback")]
    ]
    markup = InlineKeyboardMarkup(inline_buttons)
    await update.message.reply_text("Quyidagi inline tugmalardan foydalaning:", reply_markup=markup)

# Inline tugma callback
async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "info_callback":
        await query.edit_message_text(text="Bu inline tugma orqali yuborilgan javob.")

# Matnli javoblar
async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if text == "salom":
        await update.message.reply_text("Salom! Qalaysiz?")
    elif text == "yordam":
        await update.message.reply_text("Bu bot test maqsadida ishlayapti.")
    elif text == "bot haqida":
        await update.message.reply_text("Bu bot Python yordamida yaratilgan.")
    else:
        await update.message.reply_text(f"Siz yozdingiz: {update.message.text}")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("inline", inline))
    app.add_handler(CallbackQueryHandler(button_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))

    print("Bot ishga tushdi...")
    app.run_polling()
