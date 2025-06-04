from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
from keyboards.default.marketsKeyboard import markets

cashback_router=Router()

@cashback_router.message(F.text=="Keshbek olish 💵")
async def get_cashback(message:Message, state:FSMContext):
    await state.set_state("market")
    await message.answer("Mahsulotni qaysi do'kondan sotib oldingiz?:",reply_markup=markets)

@cashback_router.message(F.text.in_(['Uzum','Ozon','Yandex','Wildberries']), StateFilter("market"))
async def get_market(message:Message, state: FSMContext):
    await message.answer("Ajoyib! endi sharhingiz skrinshotini yuboring...",reply_markup=ReplyKeyboardRemove())
    await state.update_data(market=message.text)
    await state.set_state("screenshot")

@cashback_router.message(StateFilter("screenshot"), F.photo)
async def get_screenshot(message:Message, state:FSMContext):
    await state.clear()
    await message.answer("Rasm qabul qilindi!")

@cashback_router.message(StateFilter("screenshot"))
async def ignore_other_messages(message:Message):
    await message.answer("Bu rasm emas. Iltimos rasm ko'rinishida yuboring!")