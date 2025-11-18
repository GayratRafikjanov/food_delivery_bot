from operator import contains

from aiogram import F, Router
from aiogram.filters import Command, StateFilter
from aiogram import types, Dispatcher
from aiogram.fsm.context import FSMContext
from states.order_states import OrderStates

router = Router()

MENU = {
    "Qazilik": ["2 ta sasiskalik", "4 ta sasiskalik", "6 ta sasiskalik"],
    "Salatlik": ["2 ta sasiskalik", "4 ta sasiskalik", "6 ta sasiskalik"],
    "Kotletlik": ["1 ta kotlet", "2 ta kotlet"],
}

async def show_menu(message: types.Message, state:FSMContext):
    kb = types.ReplyKeyboardMarkup(
        keyboard=[[types.KeyboardButton(text=cat)] for cat in MENU.keys()],
                  resize_keyboard=True
    )
    await message.answer("Menyu dan turini tanlang:", reply_markup=kb)
    await state.set_state(OrderStates.choosing_menu)


async def category_chosen(message: types.Message,  state: FSMContext):
    cat = message.text
    if cat not in MENU:
        await message.answer("Iltimos menyudan tanlang.")
        return
    buttons = [[types.KeyboardButton(text=item)] for item in MENU[cat]]
    buttons.append([types.KeyboardButton(text="🔙 Ortga")])
    kb = types.ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
    await message.answer(f"{cat} dan tanlang:", reply_markup=kb)
    # qolganni ishlash: item tanlanganida quantity dialog
    await state.set_state(OrderStates.choosing_quantity)


async def item_chosen(message: types.Message, state: FSMContext):
    item = message.text
    # soddalashtirilgan: user item tanladi, hozir quantity to'g'ridan so'raladi
    await state.update_data(current_item=item)
    await message.answer((f"{item} ni nechta olasiz? (raqam kiriting)"))
    await state.set_state(OrderStates.confirming_order)


async def quantity_received(message: types.Message, state: FSMContext):
    try:
        qty = int(message.text.strip())
    except ValueError:
        await message.answer("Iltimos butun son kiriting.")
        return
    data = await state.get_data()
    item = data.get("currnet_item")

    cart = data.get("cart", [])
    cart.append({"item": item, "qty": qty})
    await state.update_data(cart=cart)
    await message.answer((f"{item} x {qty} savatchaga qo'shildi. / Savatcha: /cart"))
    await show_cart_summary(message, state)


async def show_cart_summary(message: types.Message, state: FSMContext):
    data= await state.get_data()
    cart = data.get("cart", [])
    if not cart:
        await message.answer("Savatcha bo'sh.")
        return
    text = "Savatcha:\n"
    for i, row in enumerate(cart, 1):
        text += f"{i}. {row['item']} - {row['qty']}\n"
    text += "\nBuyurtma berish uchun /checkout"
    await message.answer(text)


def register_handlers_cart(dp: Dispatcher):
    dp.include_router(router)


@router.message(F.text(contains="Menyu") | Command(commands=["menu"]))
async def show_menu(message):
    ...


@router.message(
        F.text(startswith="Qzalilik") |
        F.text(startswith="Salatlik") |
        F.text(startswith="Kotletlik")
)
async def category_chosen(message):
    ...


@router.message(StateFilter(OrderStates.choosing_quantity))
async def item_chosen(message, state: FSMContext):
    ...


@router.message(StateFilter(OrderStates.confirming_order))
async def quantity_received(message, state: FSMContext):
    ...


# def register_handlers_cart(dp: Dispatcher):
#     dp.message.register(show_menu, F.text(contains="Menyu") | Command(commands=["menu"])) # placeholder
#     dp.message.register(
#         category_chosen,
#             F.text(startswith="Qzalilik") |
#             F.text(startswith="Salatlik") |
#             F.text(startswith="Kotletlik")
#             )
#     dp.message.register(item_chosen, state=OrderStates.choosing_quantity)
#     dp.message.register(quantity_received, state=OrderStates.confirming_order)

