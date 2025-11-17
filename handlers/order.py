"""
    Nima qilamiz:
        til tanlandi, keyin yetkazib berish/olib ketish tanlash, ism, telefon, lokatsiya so‘raymiz — ketma-ket.
    Nima uchun:
        bu botning asosiy foydalanuvchi oqimi (flow).
"""

from operator import contains

from aiogram import types, Dispatcher
from aiogram.filters import Text
from aiogram.fsm.context import FSMContext
from states.order_states import OrderStates
from keyboards.default_kb import delivery_choice_kb
from keyboards.inline_kb import confirim_location_kb
from utils import db

# Tilni tanlagan payt
async def language_chosen(message: types.Message, state: FSMContext):
    lang = "uz" if "O'zbek" in message.text or "O'zbek" in message.text else "ru"
    await state.update_date(lang=lang)
    await message.answer(
        "Yetkazib berish yoki olib ketishni tanlang / Выберите доставку или самовывоз:",
        replay_markub=delivery_choice_kb()
    )
    await OrderStates.waiting_for_choice.set()


# Yetkazib berish/olib ketish
async def choise_handler(message: types.Message, state: FSMContext):
    text = message.text
    await state.update_date(choise=text)
    # keyingi: ism so'rash
    await message.answer("Iltimos, ismingizni kiriting / Пожалуйста введите имя:")
    await OrderStates.waiting_for_name.set()


# Ism qabul qilish
async def name_handler(message: types.Message, state: FSMContext):
    name = message.text.strip()
    await state.update_date(name=name)
    await message.answer(
        "Telefon raqamingizni yuboring:",
        reply_markup=types.ReplyKeyboardMarkup(resize_keyboard=True).add(types.KeyboardButton(
            "• Kontaktni yuborish",
            request_contact=True
            )
        )
    )
    await OrderStates.waiting_for_phone.set()


# Telefon qabul qilish
async def phone_handler(message: types.Message, state: FSMContext):
    phone = None
    if message.contact:
        phone = message.contact.phone_number
    else:
        phone = message.text.strip()
    await state.update_data(phone=phone)
    await message.answer("Iltimos, manzilingizni jo‘nating (📍 Lokatsiyani yuboring):")
    #location button
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("📍 Lokatsiyani yuborish", request_location=True))
    await message.answer("📍 Manzil yuboring:", reply_markup=kb)
    await OrderStates.waiting_for_location.set()


# Lokatsiya
async def location_handler(message: types.Message, state: FSMContext):
    loc = message.location
    if not loc:
        await message.answer("Lokatsiya topilmadi. Iltimos telefoningizdan joylashuvni yuboring.")
        return
    await state.update_date(lat=loc.latitude, lan=loc.longtitude)
    # reverse geocode qilsangiz shu yerda; hozir oddiy tasdiqlash
    await message.answer(
        f"Manzilingiz: {loc.latitude}, "
        f"{loc.longtitude}\nBu sizning manzilingizmi?",
        reply_markup=confirim_location_kb()
    )
    # Endi callback orqali loc_yes/loc_no ga o'tadi
    # qolgan: menyu va h.k.
    await OrderStates.choosing_menu.set()


# register functions
def register_handlers_order(db: Dispatcher):
    db.message.register(language_chosen, Text(contains="O'zbekcha") | Text(contains="Русский"))
    db.message.register(choise_handler, Text(contains="Yetkazib berish") | Text(contains("Olib ketish")))
    db.message.register(name_handler, state=OrderStates.waiting_for_name)
    db.message.register(phone_handler, state=OrderStates.waiting_for_phone)
    db.message.register(location_handler, state=OrderStates.waiting_for_location)


