from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery
from users.account import message_store

pay_router=Router()

@pay_router.callback_query(F.data.startswith("accept_"))
async def send_check(callback:CallbackQuery, bot:Bot):
    unique_id = callback.data.split("_")[1]

    if unique_id in message_store:
        sender_chat_id = message_store.pop(unique_id)
    
    await bot.send_message(chat_id=sender_chat_id, text="To'landi")