"""
    Nima qilamiz:
        admin ga yangi buyurtma haqida xabar yuborish, buyurtma statusini yangilash uchun.
    Nima uchun:
        admin buyurtmani qabul qilishi va holatni foydalanuvchiga yuborishi lozim.
"""

from aiogram import types,  Dispatcher
from config import ADMIN_ID


async def admin_start(_message: types.Message):
    await _message.answer("Admin bot READY!")


async def notify_admin(bot, order_summary):
    # bot obyektini uzatib, adminga xabar yuborish
    await bot.send_message(ADMIN_ID, f"Yangi buyurtma:"
                                     f"\n{order_summary}")


def register_handlers_admin(dp: Dispatcher):
    dp.message.register(admin_start, lambda e: e.from_user.id == ADMIN_ID and e.text == "/admin")
