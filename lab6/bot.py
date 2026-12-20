import json
import os
import sys
from urllib.request import urlopen


def api(method, **params):
    token = os.environ["BOT_TOKEN"]
    url = f"https://api.telegram.org/bot{token}/{method}"
    from urllib.request import Request
    request = Request(url, data=json.dumps(params).encode(),
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=40) as response:
        return json.load(response)["result"]


def run():
    if "--demo" in sys.argv:
        for text in DEMO:
            answer, buttons = reply((1, 1), text)
            print(">", text)
            print(answer, "|", " / ".join(buttons))
        return
    if not os.getenv("BOT_TOKEN"):
        sys.exit("Задайте BOT_TOKEN или добавьте --demo")
    offset = 0
    while True:
        updates = api("getUpdates", offset=offset, timeout=25)
        for update in updates:
            offset = update["update_id"] + 1
            msg = update.get("message", {})
            if "text" not in msg or "from" not in msg:
                continue
            chat = msg["chat"]["id"]
            answer, buttons = reply((chat, msg["from"]["id"]), msg["text"])
            keyboard = [[{"text": label}] for label in buttons]
            api("sendMessage", chat_id=chat, text=answer,
                reply_markup={"keyboard": keyboard, "resize_keyboard": True})


from enum import Enum, auto


class State(Enum):
    TOPIC = auto()
    TIME = auto()
    CONFIRM = auto()


sessions = {}
topics = ["ООП", "Генераторы"]
times = ["15 минут", "30 минут"]
DEMO = ["/start", "ООП", "30 минут", "Да", "Генераторы", "/cancel"]


def reply(user, text):
    if text in ("/start", "/cancel"):
        sessions.pop(user, None)
        return "Выберите тему", topics
    state, topic, duration = sessions.get(user, (State.TOPIC, "", ""))
    if state == State.TOPIC:
        if text not in topics:
            return "Выберите тему", topics
        sessions[user] = (State.TIME, text, "")
        return "Сколько времени выделить?", times
    if state == State.TIME:
        if text not in times:
            return "Выберите длительность", times
        sessions[user] = (State.CONFIRM, topic, text)
        return f"{topic}, {text}. Подтвердить?", ["Да", "Нет"]
    if text not in ("Да", "Нет"):
        return "Подтвердить план?", ["Да", "Нет"]
    sessions.pop(user)
    result = f"План занятия: {topic}, {duration}" if text == "Да" else "Отменено"
    return result, topics


if __name__ == "__main__":
    run()
