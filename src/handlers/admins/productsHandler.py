from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.filters.state import StateFilter
from aiogram.types import Message, CallbackQuery
import database.requests as request
from filters.admin import AdminFilter
from keyboards.inline.changeProducts import *

products_router = Router()
products_router.message.filter(AdminFilter())

@products_router.message(F.text == "Mahsulotlar 🛍")
async def get_products(message: Message):
    await show_products(message)

@products_router.callback_query(F.data == "add_product")
async def add_product(callback: CallbackQuery, state: FSMContext):
    # Send the message and store its ID in the state
    sent_message = await callback.message.edit_text("Mahsulot nomini kiriting:", reply_markup=cancelProduct)
    await state.update_data(bot_message_id=sent_message.message_id)
    await state.set_state("product_name")

@products_router.callback_query(F.data == "cancel_product")
async def cancel_adding_product(callback: CallbackQuery, state: FSMContext):
    # Delete the bot's message if it exists
    data = await state.get_data()
    bot_message_id = data.get("bot_message_id")
    if bot_message_id:
        await callback.message.bot.delete_message(chat_id=callback.message.chat.id, message_id=bot_message_id)

    await show_products(callback)
    await state.clear()

@products_router.message(StateFilter("product_name"))
async def receive_product_name(message: Message, state: FSMContext):
    # Delete the bot's message if it exists
    data = await state.get_data()
    bot_message_id = data.get("bot_message_id")
    if bot_message_id:
        await message.bot.delete_message(chat_id=message.chat.id, message_id=bot_message_id)

    # Add the product to the database
    await request.addProduct(message.text)
    await message.answer("Mahsulot qo'shildi ✅")
    
    await show_products(message)
    await state.clear()

@products_router.callback_query(F.data.startswith("page:"))
async def paginate_products(callback: CallbackQuery):
    products = await request.getAll_products()
    page = int(callback.data.split(":")[1])
    keyboard = get_keyboard(products, page)

    await callback.message.edit_reply_markup(reply_markup=keyboard)
    await callback.answer()

@products_router.callback_query(F.data.startswith("product:"))
async def get_product(callback: CallbackQuery):
    product_id = int(callback.data.split(":")[1])
    product = await request.getProduct_byId(product_id)
    await callback.message.edit_text(
        text=f"\"{product.product_name}\"ni mahsulotlar qatoridan o'chirasizmi?",
        reply_markup=deleting_keyboard(product_id=product_id)
    )

@products_router.callback_query(F.data.startswith("yes_"))
async def delete_product(callback: CallbackQuery):
    product_id = int(callback.data.split("_")[1])
    result = await request.deleteProduct(product_id=product_id)
    if result:
        await callback.answer(text="Mahsulot o'chirildi ✅", show_alert=True)
    else:
        await callback.answer(text="O'chirishda muammo kuzatildi", show_alert=True)

    await show_products(callback)

@products_router.callback_query(F.data == "no")
async def cancel_deleting_product(callback: CallbackQuery):
    await show_products(callback)


async def show_products(message_or_callback, page: int = 0):
    products = await request.getAll_products()

    if not products:
        if isinstance(message_or_callback, Message):
            await message_or_callback.reply("Hozircha hech qanday mahsulot yo'q!", reply_markup=addProductKeyboard)
        else:
            await message_or_callback.message.edit_text("Hozircha hech qanday mahsulot yo'q!", reply_markup=addProductKeyboard)
        return

    markup = get_keyboard(products, page)
    text = "Sizning mahsulotlaringiz:"
    
    if isinstance(message_or_callback, Message):
        await message_or_callback.answer(text, reply_markup=markup)
    else:
        await message_or_callback.message.edit_text(text, reply_markup=markup)
