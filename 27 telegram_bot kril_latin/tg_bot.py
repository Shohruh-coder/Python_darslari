from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

# TOKEN ni shu yerga yozing
TOKEN = "8508050429:AAFtcYbi-4IJmSKb227cevIz8VHP5q5j9To"

# Xabar kelganda ishlaydi
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.text:
        message_text = update.message.text
        chat_id = update.message.chat_id

        print(f"Xabar keldi: {message_text} (Chat ID: {chat_id})")

        # Javob yuborish (echo)
        await update.message.reply_text(f"Siz yozdingiz: {message_text}")

# Asosiy ishga tushirish qismi
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    # Faqat text xabarlarni ushlaydi
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot ishga tushdi...")

    # Botni ishga tushirish
    app.run_polling()

# Program start
if __name__ == "__main__":
    main()
