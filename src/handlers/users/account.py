from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
import database.requests as request
from keyboards.default.payment import withdraw, cancel
from keyboards.default.mainMenu import mainMenu

account_router=Router()

@account_router.message(F.text=="Hisobim 💳")
async def get_account(message:Message):
    account=await request.getUser_byId(message.from_user.id)
    if account.cashback_sum <= 0:    
        await message.answer(f"Sizning hisobingizda {account.cashback_sum} so'm bor.")
    else: 
        await message.answer(f"Sizning hisobingizda {account.cashback_sum} so'm bor", reply_markup=withdraw)

@account_router.message(F.text=="Pullarni yechib olish 🏧")
async def withdraw_money(message:Message, state:FSMContext):
    await state.set_state("card_number")
    await message.answer("Karta raqamingizni yozib qoldiring:", reply_markup=cancel)

@account_router.message(F.text=="Bekor qilish ❌", StateFilter("card_number"))
async def cancel_withdrawing(message:Message, state:FSMContext):
    await message.answer("Bekor qilindi ❌", reply_markup=mainMenu)
    await state.clear()