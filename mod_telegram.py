import os
import requests

try:
    from dotenv import load_dotenv
    _env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    load_dotenv(_env_path)
except ImportError:
    pass

TELEGRAM_TOKEN = (os.getenv("ANALIZ_TELEGRAM_TOKEN") or os.getenv("TELEGRAM_TOKEN") or "").strip()
CHAT_ID = (os.getenv("ANALIZ_TELEGRAM_CHAT_ID") or os.getenv("TELEGRAM_CHAT_ID") or "").strip()


def telegram_mesaj_gonder(mesaj):
    token = (os.getenv("ANALIZ_TELEGRAM_TOKEN") or os.getenv("TELEGRAM_TOKEN") or TELEGRAM_TOKEN or "").strip()
    chat_id = (os.getenv("ANALIZ_TELEGRAM_CHAT_ID") or os.getenv("TELEGRAM_CHAT_ID") or CHAT_ID or "").strip()
    if not token or not chat_id:
        return False, "Telegram yapilandirilmamis (.env eksik)"

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": mesaj,
        "parse_mode": "HTML"
    }

    try:
        session = requests.Session()
        session.trust_env = False
        response = session.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            return True, "Mesaj basariyla iletildi."
        return False, f"Telegram reddetti. Hata kodu: {response.status_code}"
    except Exception as e:
        return False, f"Baglanti hatasi: {str(e)}"
