import os
from getpass import getpass
import sys
from pathlib import Path

from dotenv import load_dotenv
from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters


TIPS = {
    "Список": "list хранит порядок и допускает повторы.",
    "Множество": "set хранит уникальные элементы.",
    "Словарь": "dict связывает ключ со значением.",
}
DEMO = ["/start", *TIPS]


def reply(user, text):
    return TIPS.get(text, "Выберите коллекцию Python"), list(TIPS)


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
