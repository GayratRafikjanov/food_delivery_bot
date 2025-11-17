from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def confirm_location_kb():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Ha", callback_data="loc_yes")],
            [InlineKeyboardButton(text="❌ Yo'q", callback_data="loc_no")],
        ],
    )
    return kb


def back_to_menu_kb():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔙 Ortga", callback_data="back_main")],
        ],
    )
    return kb


def confirm_location_kb():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Ha", callback_data="loc_yes")],
            [InlineKeyboardButton(text="❌ Yo'q", callback_data="loc_no")],
        ],
    )
    return kb