from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery, Message
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
import database.requests as request
from ..users.account import message_store
from utils.localization import get_translation
from utils.user_language import get_user_language

pay_router=Router()

@pay_router.callback_query(F.data.startswith("accept_"))
async def send_check(callback:CallbackQuery,state:FSMContext ,bot:Bot): 
    await callback.message.edit_text("To'lov chekini yuboring...")
    await state.set_state("bill")
    await state.update_data(unique_id = callback.data.split("_")[1])
    

@pay_router.callback_query(F.data.startswith("reject_"))
async def reject_payment(callback: CallbackQuery, state:FSMContext, bot:Bot):
    await state.set_state("reason")
    await callback.message.edit_text("Bekor qilish sababini ko'rsating...")
    await state.update_data(unique_id = callback.data.split("_")[1])


@pay_router.message(StateFilter("bill"))
async def send_bill(message:Message, bot:Bot, state:FSMContext):
    data = await state.get_data()
    unique_id = data.get("unique_id")

    if unique_id in message_store:
        sender_chat_id, sender_user_id = message_store.pop(unique_id)
    
    user = await request.getUser_byId(sender_user_id)
    
    await bot.copy_message(chat_id=sender_chat_id, from_chat_id=message.chat.id, message_id=message.message_id)
    await message.answer("Chek foydalanuvchiga yuborildi ✅")
    await request.update_cashback_sum(sender_chat_id,user.cashback_sum,operation="withdraw_process")
    
    await state.clear()





@pay_router.message(StateFilter("reason"))
async def send_reason(message:Message, bot:Bot, state:FSMContext):
    data = await state.get_data()
    unique_id = data.get("unique_id")

    if unique_id in message_store:
        sender_chat_id, sender_user_id = message_store.pop(unique_id)

    text=f"Sizning keshbek uchun so'rovingiz bekor qilindi❌\n\nSabab: {message.text}"
    await bot.send_message(chat_id=sender_user_id, text=get_translation("payment_rejected", await get_user_language(sender_user_id)).format(reason=message.text))
    await message.answer(text="Bekor qilinganlik haqida xabar foydalanuvchiga yuborildi!")
    await request.update_cashback_sum(sender_chat_id, operation="return_money")

    await state.clear()