import os
import logging
import google.generativeai as genai
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# ----------------------------
# LOGGING
# ----------------------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ----------------------------
# ENV VARIABLES
# ----------------------------
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN topilmadi.")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY topilmadi.")

# Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

# Gemini model
MODEL_NAME = "gemini-3-flash-preview"


# ----------------------------
# COMMAND: /start
# ----------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "Assalomu alaykum!\n\n"
        "Men Gemini AI bilan ishlaydigan Telegram botman.\n"
        "Menga oddiy savol yoki topshiriq yuboring, men javob beraman.\n\n"
        "Masalan:\n"
        "- Python kodi yozib ber\n"
        "- Matnni qisqartir\n"
        "- Reja tuzib ber\n"
        "- Inglizchaga tarjima qil"
    )
    await update.message.reply_text(text)


# ----------------------------
# GEMINI RESPONSE FUNCTION
# ----------------------------
def ask_gemini(user_text: str) -> str:
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=user_text,
        )

        if hasattr(response, "text") and response.text:
            return response.text.strip()

        return "Kechirasiz, Gemini javob qaytarmadi."
    except Exception as e:
        logger.exception("Gemini xatoligi: %s", e)
        return f"Xatolik yuz berdi: {e}"


# ----------------------------
# TEXT MESSAGE HANDLER
# ----------------------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_text = update.message.text

    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action=ChatAction.TYPING
    )

    reply = ask_gemini(user_text)

    # Telegram xabar limitiga yaqinlashsa bo‘lib yuborish
    max_len = 4000
    for i in range(0, len(reply), max_len):
        await update.message.reply_text(reply[i:i + max_len])


# ----------------------------
# ERROR HANDLER
# ----------------------------
async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error("Update %s caused error %s", update, context.error)


# ----------------------------
# MAIN
# ----------------------------
def main() -> None:
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_error_handler(error_handler)

    print("Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()