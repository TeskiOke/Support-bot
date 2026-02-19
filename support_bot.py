import json
import requests
import time

# --- НАСТРОЙКИ ---
TELEGRAM_TOKEN = "ВАШ_ТОКЕН_ТУТ"
KB_FILE = "knowledge_base.json"

def load_kb():
    try:
        with open(KB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def get_updates(offset=None):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/getUpdates"
    params = {"timeout": 30, "offset": offset}
    try:
        r = requests.get(url, params=params)
        return r.json()
    except:
        return None

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": chat_id, "text": text})

def bot_loop():
    print("Бот-поддержка запущен...")
    last_update_id = None
    kb = load_kb()
    
    while True:
        updates = get_updates(last_update_id)
        if updates and "result" in updates:
            for update in updates["result"]:
                last_update_id = update["update_id"] + 1
                if "message" in update and "text" in update["message"]:
                    chat_id = update["message"]["chat_id"]
                    user_text = update["message"]["text"].lower()
                    
                    # Ищем ответ в базе знаний
                    response = "Извините, я не знаю ответа на этот вопрос. Скоро придет человек и поможет!"
                    for key, val in kb.items():
                        if key in user_text:
                            response = val
                            break
                    
                    send_message(chat_id, response)
        
        time.sleep(1)

if __name__ == "__main__":
    if TELEGRAM_TOKEN == "ВАШ_ТОКЕН_ТУТ":
        print("Ошибка: Сначала пропиши TELEGRAM_TOKEN в коде!")
    else:
        bot_loop()
