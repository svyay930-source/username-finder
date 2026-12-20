import os
import time
import telebot
from telebot.types import LabeledPrice

TOKEN = os.getenv("BOT_TOKEN")
OWNER = "yaetb"
bot = telebot.TeleBot(TOKEN)

users = {}

@bot.message_handler(commands=['start'])
def start(message):
    uid = message.from_user.id
    users.setdefault(uid, {"checks": 0, "time": time.time(), "premium": False})
    bot.reply_to(message,
        "🔎 USERNAME FINDER\n\n"
        "Бесплатно: 5 попыток за 24 часа\n"
        "Безлимит: 15 ⭐\n\n"
        "Отправь username для проверки")

@bot.message_handler(func=lambda m: True)
def check(message):
    uid = message.from_user.id
    users.setdefault(uid, {"checks": 0, "time": time.time(), "premium": False})
    u = users[uid]

    if not u["premium"]:
        if time.time() - u["time"] >= 86400:
            u["checks"] = 0
            u["time"] = time.time()
        if u["checks"] >= 5:
            bot.reply_to(message, "Лимит исчерпан. Безлимит стоит 15 ⭐")
            return
        u["checks"] += 1

    bot.reply_to(message,
        "Проверка доступности пока не подключена.\n"
        "Получено: @" + message.text.lstrip("@"))

bot.infinity_polling()
