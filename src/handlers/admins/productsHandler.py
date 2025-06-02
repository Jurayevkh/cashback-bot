from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.filters.state import StateFilter
from aiogram.types import Message, CallbackQuery
import database.requests as request
from filters.admin import AdminFilter
from keyboards.inline.changeProducts import addProductKeyboard


products_router=Router()
products_router.message.filter(AdminFilter())


@products_router.message(F.text == "Mahsulotlar 🛍")
async def get_products(message: Message):
    products=await request.getAll_products()
    if products==[]:
        await message.reply("Hozircha hech qanday mahsulot yo'q!", reply_markup=addProductKeyboard)
    else:
        text="<b>Mahsulotlar:</b> \n"
        for index, product in enumerate(products, start=1):
            text += f"\n{index}. {product.product_name}"
        await message.answer(text=text)

@products_router.callback_query(F.data == "add_product")
async def add_product(callback:CallbackQuery, state: FSMContext):
    await state.set_state("product_name")
    await callback.message.answer("Mahsulot nomini kiriting:")

@products_router.message(StateFilter("product_name"))
async def receive_product_name(message:Message, state:FSMContext):
    result = await request.addProduct(message.text)
    await message.answer("Mahsulot qo'shildi ✅")
    await state.clear()
