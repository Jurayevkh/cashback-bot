from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery
from ..users.cashback import message_store
import database.requests as request

review_router=Router()

@review_router.callback_query(F.data.startswith("acceptReview_"))
async def accept_review(callback:CallbackQuery, bot:Bot):
    unique_id = callback.data.split("_")[1]

    if unique_id in message_store:
        sender_chat_id, sender_user_id = message_store.pop(unique_id)
    
    await bot.send_message(chat_id=sender_user_id, text="Sizning izohingiz qabul qilindi ✅. Sizning hisobingizga 5000 so'm tushdi")
    await request.update_cashback_sum(sender_user_id, 5000,"add")
    await callback.message.edit_text("Izoh qabul qilindi ✅")
    await callback.message.delete_reply_markup()

@review_router.callback_query(F.data.startswith("rejectReview_"))
async def reject_review(callback:CallbackQuery, bot:Bot):
    unique_id = callback.data.split("_")[1]

    if unique_id in message_store:
        sender_chat_id, sender_user_id = message_store.pop(unique_id)
    
    await bot.send_message(chat_id=sender_user_id, text="Sizning izohingiz qabul qilinmadi ❌")
    await callback.message.edit_text("Izoh qabul qilinmadi ❌")