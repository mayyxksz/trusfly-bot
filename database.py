import random
import string

USERS_DB = {}
DEALS_DB = {}

def get_or_create_user(user_id: int, username: str = "Пользователь"):
    if user_id not in USERS_DB:
        USERS_DB[user_id] = {
            "username": username or "Пользователь",
            "verified": True,
            "balances": {"RUB": 0.0, "USD": 0.0, "TON": 0.0, "Stars": 0},
            "wallets": {"Card": "Не привязана", "TON Wallet": "Не привязан"},
            "successful_deals": 1,
            "active_deals": 0,
            "referrals_count": 0,
            "rating": 5.0
        }
    return USERS_DB[user_id]

def generate_deal_id(length=10) -> str:
    """Генерирует случайный уникальный ID сделки"""
    letters_and_digits = string.ascii_lowercase + string.digits
    while True:
        deal_id = ''.join(random.choice(letters_and_digits) for _ in range(length))
        if deal_id not in DEALS_DB:
            return deal_id
