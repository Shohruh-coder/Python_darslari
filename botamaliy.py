from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes, CommandHandler
import wikipedia

# Wikipedia tilini o'zbek yoki rus qilish mumkin
wikipedia.set_lang("uz")  # "en" yoki "ru" ham bo'lishi mumkin

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Menga biror so‘z yuboring, men sizga Wikipedia’dan ma’lumot topib beraman 📚"
    )

# Asosiy funksiya
async def wiki_search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text

    try:
        summary = wikipedia.summary(query, sentences=3)
        await update.message.reply_text(summary)
    except wikipedia.exceptions.DisambiguationError as e:
        await update.message.reply_text(
            f"❗ Bu so‘z juda umumiy. Aniqlashtiring:\n{e.options[:5]}"
        )
    except wikipedia.exceptions.PageError:
        await update.message.reply_text("❌ Ma’lumot topilmadi!")
    except Exception as e:
        await update.message.reply_text("⚠️ Xatolik yuz berdi!")

# Botni ishga tushirish
app = ApplicationBuilder().token("8508050429:AAFtcYbi-4IJmSKb227cevIz8VHP5q5j9To").build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, wiki_search))

print("Wikipedia bot ishlayapti...")
app.run_polling()