import logging
import os
import re
import threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Dict, Optional, Tuple

from dotenv import load_dotenv
from docx import Document
from pypdf import PdfReader
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, Update
from telegram.constants import ChatAction
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)


load_dotenv()

BOT_TOKEN = os.getenv("8573787428:AAEA7I9KlWbuCHdO2KNfjFGRXjfO_Iw0pZI")
CHANNEL_USERNAME = os.getenv("CHANNEL_USERNAME", "@computerforme98")
CHANNEL_LINK = os.getenv("CHANNEL_LINK", "https://t.me/computerforme98")
YOUTUBE_LINK = os.getenv("YOUTUBE_LINK", "https://youtube.com/@shohruhjanboyev9554")
PORT = int(os.getenv("PORT", "10000"))

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN topilmadi. Render yoki .env ichiga BOT_TOKEN yozing.")


BASE_DIR = Path(__file__).resolve().parent
TEMP_DIR = BASE_DIR / "temp_files"
TEMP_DIR.mkdir(exist_ok=True)

MAX_FILE_SIZE = 20 * 1024 * 1024
DEFAULT_MODE = "auto"
USER_MODES: Dict[int, str] = {}


logging.basicConfig(
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"Bot is running")

    def log_message(self, format: str, *args) -> None:
        return


def run_health_server() -> None:
    server = HTTPServer(("0.0.0.0", PORT), HealthHandler)
    logger.info("Health server portda ishga tushdi: %s", PORT)
    server.serve_forever()


MAIN_KEYBOARD = ReplyKeyboardMarkup(
    keyboard=[
        ["/auto", "/latin", "/kiril"],
        ["/help", "/about"],
    ],
    resize_keyboard=True,
)


def get_subscribe_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("Telegram kanalga a'zo bo'lish", url=CHANNEL_LINK)],
            [InlineKeyboardButton("YouTube kanalimiz", url=YOUTUBE_LINK)],
            [InlineKeyboardButton("Obunani tekshirish", callback_data="check_sub")],
        ]
    )


async def is_user_subscribed(user_id: int, context: ContextTypes.DEFAULT_TYPE) -> bool:
    try:
        member = await context.bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ("member", "administrator", "creator")
    except Exception as exc:
        logger.warning("Obuna tekshirishda xatolik: %s", exc)
        return False


async def require_subscription(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    user = update.effective_user
    if not user:
        return False

    if await is_user_subscribed(user.id, context):
        return True

    text = (
        "Botdan foydalanish uchun kanalimizga a'zo bo'ling va YouTube kanalimizni ham ko'rib chiqing.\n\n"
        "Pastdagi tugmalardan foydalaning."
    )

    if update.message:
        await update.message.reply_text(text, reply_markup=get_subscribe_keyboard())
    elif update.callback_query and update.callback_query.message:
        await update.callback_query.message.reply_text(text, reply_markup=get_subscribe_keyboard())

    return False


CYRILLIC_RE = re.compile(r"[\u0400-\u04FF]")
LATIN_RE = re.compile(r"[A-Za-z]")


def detect_script(text: str) -> str:
    cyr = len(CYRILLIC_RE.findall(text))
    lat = len(LATIN_RE.findall(text))

    if cyr > lat:
        return "cyrillic"
    if lat > cyr:
        return "latin"
    if cyr > 0:
        return "cyrillic"
    if lat > 0:
        return "latin"
    return "unknown"


LATIN_MULTI_TO_CYR = [
    ("O‘", "Ў"), ("o‘", "ў"),
    ("O'", "Ў"), ("o'", "ў"),
    ("G‘", "Ғ"), ("g‘", "ғ"),
    ("G'", "Ғ"), ("g'", "ғ"),
    ("SH", "Ш"), ("Sh", "Ш"), ("sh", "ш"),
    ("CH", "Ч"), ("Ch", "Ч"), ("ch", "ч"),
    ("YA", "Я"), ("Ya", "Я"), ("ya", "я"),
    ("YO", "Ё"), ("Yo", "Ё"), ("yo", "ё"),
    ("YU", "Ю"), ("Yu", "Ю"), ("yu", "ю"),
    ("TS", "Ц"), ("Ts", "Ц"), ("ts", "ц"),
]

LATIN_SINGLE_TO_CYR = {
    "A": "А", "a": "а",
    "B": "Б", "b": "б",
    "D": "Д", "d": "д",
    "E": "Е", "e": "е",
    "F": "Ф", "f": "ф",
    "G": "Г", "g": "г",
    "H": "Ҳ", "h": "ҳ",
    "I": "И", "i": "и",
    "J": "Ж", "j": "ж",
    "K": "К", "k": "к",
    "L": "Л", "l": "л",
    "M": "М", "m": "м",
    "N": "Н", "n": "н",
    "O": "О", "o": "о",
    "P": "П", "p": "п",
    "Q": "Қ", "q": "қ",
    "R": "Р", "r": "р",
    "S": "С", "s": "с",
    "T": "Т", "t": "т",
    "U": "У", "u": "у",
    "V": "В", "v": "в",
    "X": "Х", "x": "х",
    "Y": "Й", "y": "й",
    "Z": "З", "z": "з",
    "'": "ъ",
    "`": "ъ",
}

CYR_TO_LATIN = {
    "А": "A", "а": "a",
    "Б": "B", "б": "b",
    "В": "V", "в": "v",
    "Г": "G", "г": "g",
    "Ғ": "G‘", "ғ": "g‘",
    "Д": "D", "д": "d",
    "Е": "E", "е": "e",
    "Ё": "Yo", "ё": "yo",
    "Ж": "J", "ж": "j",
    "З": "Z", "з": "z",
    "И": "I", "и": "i",
    "Й": "Y", "й": "y",
    "К": "K", "к": "k",
    "Қ": "Q", "қ": "q",
    "Л": "L", "л": "l",
    "М": "M", "м": "m",
    "Н": "N", "н": "n",
    "О": "O", "о": "o",
    "П": "P", "п": "p",
    "Р": "R", "р": "r",
    "С": "S", "с": "s",
    "Т": "T", "т": "t",
    "У": "U", "у": "u",
    "Ў": "O‘", "ў": "o‘",
    "Ф": "F", "ф": "f",
    "Х": "X", "х": "x",
    "Ҳ": "H", "ҳ": "h",
    "Ц": "Ts", "ц": "ts",
    "Ч": "Ch", "ч": "ch",
    "Ш": "Sh", "ш": "sh",
    "Ъ": "'", "ъ": "'",
    "Ь": "", "ь": "",
    "Э": "E", "э": "e",
    "Ю": "Yu", "ю": "yu",
    "Я": "Ya", "я": "ya",
}


def normalize_apostrophes(text: str) -> str:
    return text.replace("ʻ", "‘").replace("’", "‘").replace("`", "'")


def latin_to_cyrillic(text: str) -> str:
    result = normalize_apostrophes(text)
    for latin_seq, cyr_seq in LATIN_MULTI_TO_CYR:
        result = result.replace(latin_seq, cyr_seq)
    return "".join(LATIN_SINGLE_TO_CYR.get(char, char) for char in result)


def cyrillic_to_latin(text: str) -> str:
    return "".join(CYR_TO_LATIN.get(char, char) for char in text)


def smart_convert(text: str, mode: str) -> Tuple[str, str]:
    if mode == "latin":
        return cyrillic_to_latin(text), "Kirill -> Lotin"
    if mode == "kiril":
        return latin_to_cyrillic(text), "Lotin -> Kirill"

    script = detect_script(text)
    if script == "latin":
        return latin_to_cyrillic(text), "Auto: Lotin -> Kirill"
    if script == "cyrillic":
        return cyrillic_to_latin(text), "Auto: Kirill -> Lotin"
    return text, "Aniqlanmadi"


def read_text_file_with_fallback(file_path: Path) -> str:
    raw_bytes = file_path.read_bytes()
    encodings = ["utf-8", "utf-8-sig", "cp1251", "windows-1251", "latin-1"]

    for encoding in encodings:
        try:
            return raw_bytes.decode(encoding)
        except UnicodeDecodeError:
            continue

    raise UnicodeDecodeError("unknown", b"", 0, 1, "Kodirovka aniqlanmadi")


def replace_paragraph_text_preserve_style(paragraph, new_text: str) -> None:
    if not paragraph.runs:
        paragraph.add_run(new_text)
        return

    paragraph.runs[0].text = new_text
    for run in paragraph.runs[1:]:
        run.text = ""


def convert_docx_file(input_path: Path, output_path: Path, mode: str) -> str:
    doc = Document(str(input_path))
    found_label: Optional[str] = None

    def convert_full_text(text: str) -> str:
        nonlocal found_label
        converted, label = smart_convert(text, mode)
        if found_label is None and label != "Aniqlanmadi":
            found_label = label
        return converted

    def process_paragraphs(paragraphs) -> None:
        for paragraph in paragraphs:
            original_text = paragraph.text
            if original_text and original_text.strip():
                replace_paragraph_text_preserve_style(paragraph, convert_full_text(original_text))

    def process_tables(tables) -> None:
        for table in tables:
            for row in table.rows:
                for cell in row.cells:
                    process_paragraphs(cell.paragraphs)
                    process_tables(cell.tables)

    process_paragraphs(doc.paragraphs)
    process_tables(doc.tables)

    for section in doc.sections:
        process_paragraphs(section.header.paragraphs)
        process_tables(section.header.tables)
        process_paragraphs(section.footer.paragraphs)
        process_tables(section.footer.tables)

    doc.save(str(output_path))
    return found_label or "Aniqlanmadi"


def extract_text_from_pdf(input_path: Path) -> str:
    reader = PdfReader(str(input_path))
    return "\n\n".join((page.extract_text() or "") for page in reader.pages).strip()


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        await update.message.reply_text(
            "Botga xush kelibsiz. Avval kanalga a'zo bo'ling, keyin matn yoki fayl yuboring.",
            reply_markup=get_subscribe_keyboard(),
        )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await require_subscription(update, context):
        return

    text = (
        "Foydalanish:\n"
        "/start - botni ishga tushirish\n"
        "/auto - avtomatik rejim\n"
        "/latin - Kirill -> Lotin\n"
        "/kiril - Lotin -> Kirill\n"
        "/about - bot haqida\n\n"
        "Qo'llab-quvvatlanadi:\n"
        "- oddiy matn\n"
        "- .txt\n"
        "- .docx\n"
        "- .pdf\n\n"
        "Eslatma: PDF faqat matnli bo'lsa ishlaydi."
    )
    if update.message:
        await update.message.reply_text(text, reply_markup=MAIN_KEYBOARD)


async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await require_subscription(update, context):
        return

    if update.message:
        await update.message.reply_text(
            "Bu bot o'zbekcha lotin va kirill yozuvlarini o'zaro aylantiradi.\n"
            "TXT, DOCX va text-based PDF fayllar bilan ishlaydi.",
            reply_markup=MAIN_KEYBOARD,
        )


async def set_auto(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await require_subscription(update, context):
        return

    USER_MODES[update.effective_user.id] = "auto"
    if update.message:
        await update.message.reply_text("Rejim: AUTO", reply_markup=MAIN_KEYBOARD)


async def set_latin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await require_subscription(update, context):
        return

    USER_MODES[update.effective_user.id] = "latin"
    if update.message:
        await update.message.reply_text("Rejim: Kirill -> Lotin", reply_markup=MAIN_KEYBOARD)


async def set_kiril(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await require_subscription(update, context):
        return

    USER_MODES[update.effective_user.id] = "kiril"
    if update.message:
        await update.message.reply_text("Rejim: Lotin -> Kirill", reply_markup=MAIN_KEYBOARD)


async def check_sub_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if not query:
        return

    await query.answer()
    user_id = query.from_user.id

    if await is_user_subscribed(user_id, context):
        USER_MODES.setdefault(user_id, DEFAULT_MODE)
        await query.edit_message_text(
            "Obuna tasdiqlandi.\n\nEndi botdan foydalanishingiz mumkin.\nMatn yoki fayl yuboring."
        )
    else:
        await query.answer("Hali Telegram kanalga a'zo bo'lmagansiz.", show_alert=True)


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return
    if not await require_subscription(update, context):
        return

    incoming_text = update.message.text.strip()
    if not incoming_text:
        await update.message.reply_text("Iltimos, matn yuboring.")
        return

    mode = USER_MODES.get(update.effective_user.id, DEFAULT_MODE)

    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action=ChatAction.TYPING)

    converted_text, label = smart_convert(incoming_text, mode)
    if converted_text == incoming_text and label == "Aniqlanmadi":
        await update.message.reply_text("Matn yozuv turini aniqlay olmadim.", reply_markup=MAIN_KEYBOARD)
        return

    await update.message.reply_text(f"{label}\n\n{converted_text}", reply_markup=MAIN_KEYBOARD)


async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.document:
        return
    if not await require_subscription(update, context):
        return

    document = update.message.document
    mode = USER_MODES.get(update.effective_user.id, DEFAULT_MODE)
    file_name = document.file_name or "input"
    extension = Path(file_name).suffix.lower()

    if extension not in [".txt", ".docx", ".pdf"]:
        await update.message.reply_text("Faqat .txt, .docx va .pdf fayllar qo'llab-quvvatlanadi.")
        return

    if document.file_size and document.file_size > MAX_FILE_SIZE:
        await update.message.reply_text("Fayl juda katta. 20 MB dan kichik fayl yuboring.")
        return

    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action=ChatAction.TYPING)

    input_path = TEMP_DIR / f"{document.file_unique_id}_input{extension}"
    output_path = TEMP_DIR / (
        f"{document.file_unique_id}_output.docx" if extension == ".docx" else f"{document.file_unique_id}_output.txt"
    )

    try:
        telegram_file = await document.get_file()
        await telegram_file.download_to_drive(custom_path=str(input_path))

        if extension == ".txt":
            try:
                text = read_text_file_with_fallback(input_path)
            except UnicodeDecodeError:
                await update.message.reply_text("TXT fayl kodirovkasini o'qiy olmadim. UTF-8 yoki Windows-1251 yuboring.")
                return

            converted_text, label = smart_convert(text, mode)
            output_path.write_text(converted_text, encoding="utf-8")
            await update.message.reply_document(
                document=output_path.open("rb"),
                filename=f"translit_{Path(file_name).stem}.txt",
                caption=f"Tayyor fayl: {label}",
            )
            return

        if extension == ".docx":
            label = convert_docx_file(input_path, output_path, mode)
            await update.message.reply_document(
                document=output_path.open("rb"),
                filename=f"translit_{Path(file_name).name}",
                caption=f"Tayyor DOCX: {label}",
            )
            return

        text = extract_text_from_pdf(input_path)
        if not text.strip():
            await update.message.reply_text("Bu PDF ichidan matn topilmadi. Ehtimol bu skanerlangan PDF.")
            return

        converted_text, label = smart_convert(text, mode)
        output_path.write_text(converted_text, encoding="utf-8")
        await update.message.reply_document(
            document=output_path.open("rb"),
            filename=f"translit_{Path(file_name).stem}.txt",
            caption=f"PDF matnidan tayyorlangan translit fayl: {label}",
        )
    except Exception:
        logger.exception("Faylni qayta ishlashda xatolik")
        await update.message.reply_text("Faylni translit qilishda xatolik yuz berdi.")
    finally:
        for path in (input_path, output_path):
            try:
                if path.exists():
                    path.unlink()
            except Exception:
                logger.warning("Vaqtinchalik faylni o'chirib bo'lmadi: %s", path)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.exception("Xatolik yuz berdi", exc_info=context.error)


def main() -> None:
    health_thread = threading.Thread(target=run_health_server, daemon=True)
    health_thread.start()

    application: Application = ApplicationBuilder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("about", about_command))
    application.add_handler(CommandHandler("auto", set_auto))
    application.add_handler(CommandHandler("latin", set_latin))
    application.add_handler(CommandHandler("kiril", set_kiril))
    application.add_handler(CallbackQueryHandler(check_sub_callback, pattern="^check_sub$"))
    application.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    application.add_error_handler(error_handler)

    logger.info("Bot ishga tushdi")
    application.run_polling(allowed_updates=Update.ALL_TYPES, drop_pending_updates=True)


if __name__ == "__main__":
    main()
