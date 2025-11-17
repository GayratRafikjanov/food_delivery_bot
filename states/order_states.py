"""
    Nima qilamiz:
        foydalanuvchi qaysi bosqichda ekanini saqlaymiz (ism-soʻrash, telefon, manzil, menyu).
    Nima uchun:
        bot so‘rovlarni to‘g‘ri ketma-ket qabul qilishi uchun kerak (FSM).
"""

from aiogram.fsm.state import StatesGroup, State

class OrderStates(StatesGroup):
    """FSM states for managing user order flow"""
    waiting_for_language: State = State()      # Language selection
    waiting_for_choice: State = State()        # Delivery or pickup
    waiting_for_name: State = State()          # User name input
    waiting_for_phone: State = State()         # Phone number input
    waiting_for_location: State = State()      # Location/address input
    choosing_menu: State = State()             # Menu item selection
    choosing_quantity: State = State()         # Quantity selection
    confirming_order: State = State()          # Order confirmation

