"""
    Nima qilamiz:
        buyurtma yakunida to‘lov usulini ko‘rsatamiz va tashqi to‘lov provayderiga yo‘naltirish uchun link olamiz.
    Nima uchun:
        real to‘lovni qabul qilish uchun.
"""

from aiogram import types, Dispatcher
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

async def checkout_cmd(message: types.Message, state: FSMContext):
    date = await state.get_data()
    cart = date.get("cart", [])
    if not cart:
        await message.answer("Savatcha bo'sh!")
        return
    # soddalashtirilgan: summa hisoblanmaydi, test link yuboramiz
    await message.answer("To‘lov usulini tanlang:"
                         "\n1) Click"
                         "\n2) Payme"
                         "\n\n(Hozir test link yuboriladi)")
    await message.answer("To‘lov uchun: https://example.com/fake_payment_link")
    # keyin to'lov tekshirish va order yaratishni qo'shing


def register_handlers_payment(dp: Dispatcher):
    dp.message.register(checkout_cmd, Command(commands=["checkout"]))
