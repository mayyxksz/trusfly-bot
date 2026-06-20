import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("Переменная окружения BOT_TOKEN не задана!")

# Юзернеймы пользователей с правами на фейк-оплату (без знака @)
VIP_USERS = ["mayyneed", "pyhuvad"]
