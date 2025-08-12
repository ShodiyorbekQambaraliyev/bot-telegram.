# file: bot_step4.py
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "7615299121:AAGP5yQZ-QcEunv6p-xtXAX-rpZXNydlrL8"

# 1. Rasm yuborish
async def send_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo_url = "https://picsum.photos/500/300"  # Tasodifiy rasm URL
    await update.message.reply_photo(photo_url, caption="Mana sizga rasm 📷")

# 2. Video yuborish
async def send_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    video_url = "https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4"
    await update.message.reply_video(video_url, caption="Mana video 🎥")

# 3. Foydalanuvchidan rasm qabul qilish
async def receive_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file_id = update.message.photo[-1].file_id
    file = await context.bot.get_file(file_id)
    await file.download_to_drive(f"received_photo.jpg") 
    await update.message.reply_text("Rasmingiz qabul qilindi va saqlandi ✅")

# 4. Foydalanuvchidan fayl qabul qilish
async def receive_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file = await context.bot.get_file(update.message.document.file_id)
    await file.download_to_drive(update.message.document.file_name)
    await update.message.reply_text("Faylingiz qabul qilindi va saqlandi ✅")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("photo", send_photo))
    app.add_handler(CommandHandler("video", send_video))

    app.add_handler(MessageHandler(filters.PHOTO, receive_photo))
    app.add_handler(MessageHandler(filters.Document.ALL, receive_document))

    print("Bot ishga tushdi...")
    app.run_polling()
