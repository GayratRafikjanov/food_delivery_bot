from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def language_kb():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🇺🇿 O'zbekcha")],
            [KeyboardButton(text="🇷🇺 Русскийa")],
        ],
        resize_keyboard=True
    )
    return kb


def delivery_choice_kb():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🚚 Yetkazib berish")],
            [KeyboardButton(text="🛍 Olib ketish")],
        ],
        resize_keyboard=True
    )
    return kb