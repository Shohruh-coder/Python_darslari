from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import requests

app = Flask(__name__)
CORS(app)

BOT_TOKEN = os.getenv("8691841724:AAHV2hLOd0j8_6Z1lGLWhhAraxcFfklUn5U, "")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")


def _format_message(data: dict) -> str:
    title = data.get("tur", "Yangi xabar")
    lines = [
        "Yangi murojaat:",
        f"Tur: {title}",
    ]

    mapping = [
        ("ism", "Ism"),
        ("telefon", "Telefon"),
        ("email", "Email"),
        ("mavzu", "Mavzu"),
        ("quiz_turi", "Quiz turi"),
        ("ball", "Ball"),
        ("xabar", "Xabar"),
        ("savol", "Savol"),
        ("izoh", "Izoh"),
        ("sayt", "Sayt"),
    ]

    for key, label in mapping:
        val = data.get(key)
        if val:
            lines.append(f"{label}: {val}")

    return "\n".join(lines)


def _send_to_telegram(text: str) -> tuple[bool, str]:
    if not BOT_TOKEN or not CHAT_ID:
        return False, "TELEGRAM_BOT_TOKEN yoki TELEGRAM_CHAT_ID o'rnatilmagan"

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
    }

    try:
        resp = requests.post(url, json=payload, timeout=10)
        if resp.ok:
            return True, ""
        return False, f"Telegram xato: {resp.status_code}"
    except requests.RequestException as exc:
        return False, f"Telegramga ulanishda xato: {exc}"


@app.route("/", methods=["GET"])
def home():
    return jsonify({"ok": True, "xabar": "Bot server ishlayapti"})


@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or {}

    if not data:
        return jsonify({"ok": False, "xato": "Bo'sh so'rov"}), 400

    if not data.get("ism"):
        return jsonify({"ok": False, "xato": "'ism' maydoni majburiy"}), 400

    if data.get("tur") != "Quiz natijasi":
        return jsonify({"ok": False, "xato": "Faqat quiz natijasi qabul qilinadi"}), 400

    if not data.get("ball"):
        return jsonify({"ok": False, "xato": "'ball' maydoni majburiy"}), 400

    message = _format_message(data)
    success, error = _send_to_telegram(message)

    if not success:
        return jsonify({"ok": False, "xato": error}), 500

    return jsonify({"ok": True, "xabar": "Muvaffaqiyatli yuborildi"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)
