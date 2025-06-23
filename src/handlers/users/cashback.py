import asyncio
import uuid

from aiogram import Router, F, Bot
from aiogram.types import Message
from aiogram.types import InlineKeyboardMarkup,InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
from keyboards.default.marketsKeyboard import markets
from keyboards.default.mainMenu import mainMenu
from keyboards.default.payment import cancel

from data.config import ADMINS

cashback_router=Router()

message_store={}

@cashback_router.message(F.text=="Keshbek olish 💵")
async def get_cashback(message:Message, state:FSMContext):
    await state.set_state("market")
    await message.answer("Mahsulotni qaysi do'kondan sotib oldingiz?:",reply_markup=markets)

@cashback_router.message(F.text.in_(['Uzum','Ozon','Yandex','Wildberries']), StateFilter("market"))
async def get_market(message:Message, state: FSMContext):
    await message.answer("Ajoyib! endi sharhingiz skrinshotini yuboring...",reply_markup=cancel)
    await state.update_data(market=message.text)
    await state.set_state("screenshot")

@cashback_router.message(F.text=="Bekor qilish ❌", StateFilter("screenshot"))
async def cancel_screenshot(message:Message, state:FSMContext):
    await message.delete()
    await message.answer("Bekor qilindi ❌",reply_markup=mainMenu)
    await state.clear()

@cashback_router.message(StateFilter("screenshot"), F.photo)
async def get_screenshot(message:Message, state:FSMContext, bot:Bot):
    await state.clear()

    unique_id = str(uuid.uuid4())[:8]

    message_store[unique_id] = (message.chat.id, message.from_user.id)
    
    checkKeyboards=InlineKeyboardMarkup(inline_keyboard=[
        [
        InlineKeyboardButton(text="Tekshirildi ✅", callback_data=f"acceptReview_{unique_id}"),
        InlineKeyboardButton(text="Bekor qilish ❌", callback_data=f"rejectReview_{unique_id}"),
        ],
    ])

    for admin in ADMINS:
        await bot.forward_message(chat_id=admin, from_chat_id=message.chat.id, message_id=message.message_id)
        await bot.send_message(chat_id=admin,text="Yangi sharh keldi", reply_markup=checkKeyboards)
        await asyncio.sleep(0.05)
    await message.answer("Rasm qabul qilindi!\n\nSharhingiz ko'rib chiqishga yuborildi.\nTekshirib bo'lgach keshbek qaytariladi.", reply_markup=mainMenu)

@cashback_router.message(StateFilter("screenshot"))
async def ignore_other_messages(message:Message):
    await message.answer("Bu rasm emas. Iltimos rasm ko'rinishida yuboring!")