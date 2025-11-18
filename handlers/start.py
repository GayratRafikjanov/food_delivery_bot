"""
    Nima qilamiz:
        /start buyrug‘i va til tanlashni boshqaramiz.
    Nima uchun:
        foydalanuvchini birinchi ko‘ruvda qayerga yo‘naltirish (til, delivery) kerak.
"""

from aiogram import types, Dispatcher
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from states.order_states import OrderStates
from keyboards.default_kb import language_kb
from utils import db


async def start_handler(message: types.Message, state: FSMContext):
    db.init_db() # DB yaratilganini tekshirish
    await message.answer(
        "Assalomu alaykum 😊 "
        "\nTilni tanlang / Выберите язык:",
                reply_markup=language_kb()
    )
    await state.set_state(OrderStates.waiting_for_language)

def register_handlers_start(dp: Dispatcher):
    dp.message.register(start_handler, Command(commands=["start"]))

