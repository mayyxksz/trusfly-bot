from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Создать сделку", callback_data="create_deal")],
        [
            InlineKeyboardButton(text="💼 Мои сделки", callback_data="my_deals"),
            InlineKeyboardButton(text="🔒 Верификация", callback_data="verification")
        ],
        [
            InlineKeyboardButton(text="💳 Реквизиты", callback_data="requisites"),
            InlineKeyboardButton(text="🌐 Язык", callback_data="change_lang")
        ],
        [
            InlineKeyboardButton(text="🔗 Рефералы", callback_data="referrals"),
            InlineKeyboardButton(text="ℹ️ Подробнее", callback_data="about_info")
        ],
        [
            InlineKeyboardButton(text="📢 Trusfly News ↗️", url="https://t.me"),
            InlineKeyboardButton(text="📁 Обращения", callback_data="tickets")
        ],
        [InlineKeyboardButton(text="👥 Поддержка ↗️", url="https://t.me")],
        [InlineKeyboardButton(text="🤖 Mini-приложение 🗖", callback_data="mini_app")]
    ])

def get_back_kb(callback_data: str = "back_to_menu") -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="↩️ Назад", callback_data=callback_data)]
    ])

def get_requisites_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="💵 Фиат", callback_data="req_fiat"),
            InlineKeyboardButton(text="💼 Крипта", callback_data="req_crypto"),
            InlineKeyboardButton(text="⭐ Stars", callback_data="req_stars")
        ],
        [
            InlineKeyboardButton(text="📈 Пополнить баланс", callback_data="deposit"),
            InlineKeyboardButton(text="📉 Вывод средств", callback_data="withdraw")
        ],
        [InlineKeyboardButton(text="↩️ Назад", callback_data="back_to_menu")]
    ])

def get_languages_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
            InlineKeyboardButton(text="🇺🇸 English", callback_data="lang_en")
        ],
        [
            InlineKeyboardButton(text="🇹🇯 Тоҷикӣ", callback_data="lang_tj"),
            InlineKeyboardButton(text="🇺🇿 O'zbekcha", callback_data="lang_uz")
        ],
        [InlineKeyboardButton(text="↩️ Назад", callback_data="back_to_menu")]
    ])

def get_fsm_role_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="👤 Я продавец", callback_data="role_seller"),
            InlineKeyboardButton(text="👥 Я покупатель", callback_data="role_buyer")
        ],
        [InlineKeyboardButton(text="↩️ Назад", callback_data="back_to_menu")]
    ])

def get_fsm_currency_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💸 Любая валюта", callback_data="currency_any")],
        [
            InlineKeyboardButton(text="💼 Cryptocurrency", callback_data="currency_crypto"),
            InlineKeyboardButton(text="⭐ Telegram Stars", callback_data="currency_stars")
        ],
        [InlineKeyboardButton(text="↩️ Назад", callback_data="back_to_role")]
    ])

def get_fsm_back_to_currency_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="↩️ Назад", callback_data="back_to_currency")]
    ])

def get_fsm_back_to_amount_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="↩️ Назад", callback_data="back_to_amount")]
    ])

def get_created_deal_kb(deal_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📢 Отправить заявку на сделку", switch_inline_query=f"deal_{deal_id}")],
        [InlineKeyboardButton(text="❌ Отменить сделку", callback_data=f"cancel_deal_{deal_id}")],
        [InlineKeyboardButton(text="↩️ Назад", callback_data="back_to_menu")]
    ])

def get_buyer_payment_kb(deal_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Я оплатил", callback_data=f"buyer_paid_{deal_id}")],
        [InlineKeyboardButton(text="❌ Отменить сделку", callback_data=f"cancel_deal_{deal_id}")]
    ])
