"""
    Nima qilamiz:
        til tanlandi, keyin yetkazib berish/olib ketish tanlash, ism, telefon, lokatsiya so‘raymiz — ketma-ket.
    Nima uchun:
        bu botning asosiy foydalanuvchi oqimi (flow).
"""

from aiogram import F, Router
from aiogram import types, Dispatcher
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from states.order_states import OrderStates
from keyboards.default_kb import delivery_choice_kb
from keyboards.inline_kb import confirm_location_kb

router = Router()


# Tilni tanlagan payt
async def language_chosen(message: types.Message, state: FSMContext):
    # Agar user "O'zbekcha" yo "Oʻzbek" yossa 'uz', agar unaqa bomasa 'ru'
    lang = "uz" if ("O'zbek" in message.text or "O'zbek" in message.text) else "ru"
    await state.update_data(lang=lang)
    await message.answer(
        "Yetkazib berish yoki olib ketishni tanlang / Выберите доставку или самовывоз:",
        reply_markup=delivery_choice_kb()
    )
    await state.set_state(OrderStates.waiting_for_choice)


# Yetkazib berish/olib ketish
async def choise_handler(message: types.Message, state: FSMContext):
    text = message.text
    await state.update_data(choise=text)
    # keyingi: name so'rash
    await message.answer("Iltimos, ismingizni kiriting / Пожалуйста введите имя:")
    await state.set_state(OrderStates.waiting_for_name)


# Ism qabul qilish
async def name_handler(message: types.Message, state: FSMContext):
    name = message.text.strip()
    await state.update_data(name=name)
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("• Kontaktni yuborish", request_contact=True))
    await message.answer(
        "Telefon raqamingizni yuboring:",
        reply_markup=kb
        # reply_markup=types.ReplyKeyboardMarkup(resize_keyboard=True).add(types.KeyboardButton(
        #     "• Kontaktni yuborish",
        #     request_contact=True
        #     )
        # )
    )
    await state.set_state(OrderStates.waiting_for_phone)


# Telefon qabul qilish
async def phone_handler(message: types.Message, state: FSMContext):
    phone = None
    if message.contact:
        phone = message.contact.phone_number
    else:
        phone = message.text.strip()
    await state.update_data(phone=phone)
    #location button
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("📍 Lokatsiyani yuborish", request_location=True))
    await message.answer("📍 Manzil yuboring:", reply_markup=kb)
    await state.set_state(OrderStates.waiting_for_location)


# Lokatsiya
async def location_handler(message: types.Message, state: FSMContext):
    loc = message.location
    if not loc:
        await message.answer("Lokatsiya topilmadi. Iltimos telefoningizdan joylashuvni yuboring.")
        return
    # message.location.da latitude va longitude mavjud
    await state.update_data(lat=loc.latitude, lon=loc.longitude)
    # reverse-geocode qilinmasa ham foydalanuvchiga koordinatalarni ko'rsatib tasdiqlatish
    await message.answer(
        f"Manzilingiz: {loc.latitude}, {loc.longitude}\nBu sizning manzilingizmi?",
        reply_markup=confirm_location_kb()
    )
    # Endi callback orqali loc_yes/loc_no ga o'tadi
    # (callback handlerlar boshqa faylda bo'lishi kerak)
    # Endi callback orqali loc_yes/loc_no ga o'tadi
    await state.set_state(OrderStates.choosing_menu)


# register functions

def register_handlers_order(dp: Dispatcher):
    dp.include_router(router)


@router.message(F.text(contains="O'zbekcha") | F.text(contains="Русский"))
async def language_chosen(message):
    ...


@router.message(F.text(contains="Yetkazib berish") | F.text(contains="Olib ketish"))
async def choise_handler(message):
    ...


@router.message(StateFilter(OrderStates.waiting_for_name))
async def name_handler(message, state: FSMContext):
    ...


@router.message(StateFilter(OrderStates.waiting_for_phone))
async def phone_handler(message, state: FSMContext):
    ...


@router.message(StateFilter(OrderStates.waiting_for_location))
async def location_handler(message, state: FSMContext):
    ...


# def register_handlers_order(dp: Dispatcher):
#     dp.message.register(language_chosen, F.text(contains="O'zbekcha") | F.text(contains="Русский"))
#     dp.message.register(choise_handler, F.text(contains="Yetkazib berish") | F.text(contains="Olib ketish"))
#     dp.message.register(name_handler, state=OrderStates.waiting_for_name)
#     dp.message.register(phone_handler, state=OrderStates.waiting_for_phone)
#     dp.message.register(location_handler, state=OrderStates.waiting_for_location)






