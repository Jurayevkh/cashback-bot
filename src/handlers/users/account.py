from aiogram import Router, F
from aiogram.types import Message
import database.requests as request

account_router=Router()

@account_router.message(F.text=="Hisobim 💳")
async def get_account(message:Message):
    account=await request.getUser_byId(message.from_user.id)
    await message.answer(f"Sizning hisobingizda {account.cashback_sum} so'm bor.")