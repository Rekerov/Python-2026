import os
from getpass import getpass
import sys
from pathlib import Path

from dotenv import load_dotenv
from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters


from enum import Enum, auto


class State(Enum):
    TOPIC = auto()
    TIME = auto()
    CONFIRM = auto()


# Ключ состоит из идентификаторов чата и пользователя.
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


async def handle(update: Update, context):
    # Один и тот же обработчик принимает команды и нажатия кнопок.
    user = (update.effective_chat.id, update.effective_user.id)
    text = update.effective_message.text
    if text.startswith("/"):
        text = text.split("@")[0]
    answer, buttons = reply(user, text)
    keyboard = ReplyKeyboardMarkup([[x] for x in buttons], resize_keyboard=True)
    await update.effective_message.reply_text(answer, reply_markup=keyboard)


def build(token, request=None):
    builder = Application.builder().token(token)
    if request is not None:
        builder.request(request)
    app = builder.build()
    app.add_handler(CommandHandler(["start", "cancel"], handle))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    return app


def main():
    if "--demo" in sys.argv:
        for text in DEMO:
            answer, buttons = reply((1, 1), text)
            print(">", text)
            print(answer, "|", " / ".join(buttons))
        return
    # Токен хранится только на компьютере владельца.
    load_dotenv(Path(__file__).with_name(".env"))
    token = os.getenv("BOT_TOKEN")
    if not token:
        token = getpass("Токен от BotFather: ").strip()
    if not token:
        sys.exit("Токен не введён")
    build(token).run_polling()


if __name__ == "__main__":
    main()
