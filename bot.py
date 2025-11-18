"""This file is the file that starts the bot — this is the "start" button:
        we start the bot and connect the handlers (message processing module).
   Why: without this file, the entire application will not work — it collects all the parts."""

import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.bot import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from config import BOT_TOKEN
from handlers import (start, order,
                      cart, payment, admin)     # noqa E402


order.register_handlers_order(dp)

# Bot va dispatcher yaratiladi
bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)

dp = Dispatcher(storage=MemoryStorage())

# handlerlarni ro'yxatdan o'tkazamiz
start.register_handlers_start(dp)
order.register_handlers_order(dp)
cart.register_handlers_cart(dp)
payment.register_handlers_payment(dp)
admin.register_handlers_admin(dp)

"""
    Misoluchun shu conditionni yozdik bot.py ni run qildik
     agar shu condition ichida yozilgan method, boshqa file yoki boshqa joyda yozilgan bolsa, u method lar ishlamaydi
      faqatgina biz run qilayotgan file ning ichidagi, condition ichidagi method ishlaydi
       qopol qilib aytganda, qolganlariga STOP dep turadi.
 """

if __name__ == "__main__":
    print("BOT STARTED...")
    try:
        asyncio.run(dp.start_polling(bot))
    finally:
        asyncio.run(bot.session.close())
