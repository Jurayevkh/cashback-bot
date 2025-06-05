import re
import asyncio
import uuid

from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
import database.requests as request
from keyboards.default.payment import withdraw, cancel
from keyboards.inline.card import checkCard
from keyboards.default.mainMenu import mainMenu

from data.config import ADMINS

account_router=Router()
card_regex = re.compile(r"^\d{4}[\s\-]?\d{4}[\s\-]?\d{4}[\s\-]?\d{4}$")

message_store={}

@account_router.message(F.text=="Hisobim 💳")
async def get_account(message:Message):
    account=await request.getUser_byId(message.from_user.id)
    if account.cashback_sum <= 0:    
        await message.answer(f"Sizning hisobingizda {account.cashback_sum} so'm bor.")
    else: 
        await message.answer(f"Sizning hisobingizda {account.cashback_sum} so'm bor", reply_markup=withdraw)

@account_router.message(F.text=="Pullarni yechish 🏧")
async def withdraw_money(message:Message, state:FSMContext):
    await state.set_state("card_number")
    await message.answer("Karta raqamingizni yozib qoldiring:", reply_markup=cancel)


@account_router.message(F.text=="Bekor qilish ❌", StateFilter("card_number"))
async def cancel_withdrawing(message:Message, state:FSMContext):
    await message.answer("Bekor qilindi ❌", reply_markup=mainMenu)
    await state.clear()

@account_router.message(F.text.func(lambda text: re.fullmatch(card_regex, text)), StateFilter("card_number"))
async def get_card_number(message:Message, state:FSMContext):
    await message.answer(f"{message.text} bu karta aniq siznikimi?", reply_markup=checkCard)
    await state.update_data(card_number=message.text)

@account_router.callback_query(F.data=="confirm")
async def confirm_card(callback:CallbackQuery, state:FSMContext, bot:Bot):
    data=await state.get_data()
    card_number=data.get("card_number")
    profile= await request.getUser_byId(callback.from_user.id)

    await callback.message.delete()
    await callback.message.answer(f"{card_number} kartangiz qabul qilindi!", reply_markup=mainMenu)
    await state.clear()

    unique_id = str(uuid.uuid4())[:8]

    # message_store[unique_id] = (message.message_id, message.chat.id, message.from_user.id)

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ To'landi", callback_data=f"accept_{unique_id}"),
             InlineKeyboardButton(text="❌ Bekor qilish", callback_data=f"reject_{unique_id}"),
            ],
        ]
    )
    for admin in ADMINS:
        # await bot.forward_message(chat_id=admin, from_chat_id=message.chat.id, message_id=message.message_id)
        text=f"""<a href=\"tg://user?id={callback.from_user.id}\">{callback.from_user.full_name}</a> {profile.cashback_sum} so'm keshbek olmoqchi.\nKarta raqam: {card_number}"""
        await bot.send_message(chat_id=admin,text=text, reply_markup=keyboard)
        await asyncio.sleep(0.05)
    await callback.message.reply("Keshbekingiz jarayonda. Ko'rib chiqilgach keshbek sizga yuboriladi.")



@account_router.callback_query(F.data=="decline")
async def decline_card(callback:CallbackQuery, state:FSMContext):
    await callback.message.delete()
    await callback.message.answer("Bekor qilindi ❌", reply_markup=mainMenu)
    await state.clear()

@account_router.message(StateFilter("card_number"))
async def other_messages(message:Message):
    await message.answer("Tushunarsiz ma'lumot iltimos karta raqamining o'zini yuboring")
