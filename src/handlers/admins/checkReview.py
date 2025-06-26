from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery
from ..users.cashback import message_store
import database.requests as request
import logging
from utils.localization import get_translation
from utils.user_language import get_user_language

logger = logging.getLogger(__name__)

review_router = Router()
CASHBACK_AMOUNT = 5000  

async def handle_review(callback: CallbackQuery, bot: Bot, accepted: bool):
    if "_" not in callback.data:
        await callback.answer("Noto'g'ri formatdagi callback ma'lumotlari.", show_alert=True)
        return

    unique_id = callback.data.split("_")[1]

    if unique_id not in message_store:
        await callback.answer("Izoh topilmadi yoki allaqachon qabul qilingan/rejected.", show_alert=True)
        return

    sender_chat_id, sender_user_id = message_store.pop(unique_id)
    lang_sender = await get_user_language(sender_user_id)

    if accepted:
        # Localized message sent to the user
        await bot.send_message(
            chat_id=sender_user_id,
            text=get_translation("review_accepted", lang_sender).format(amount=CASHBACK_AMOUNT)
        )
        await request.update_cashback_sum(sender_user_id, CASHBACK_AMOUNT, "add")
        await callback.message.edit_text("Izoh qabul qilindi ✅")
        logger.info(f"Review accepted for user_id: {sender_user_id}")
    else:
        # Localized message sent to the user
        await bot.send_message(
            chat_id=sender_user_id,
            text=get_translation("review_rejected", lang_sender)
        )
        await callback.message.edit_text("Izoh qabul qilinmadi ❌")
        logger.info(f"Review rejected for user_id: {sender_user_id}")


@review_router.callback_query(F.data.startswith("acceptReview_"))
async def accept_review(callback: CallbackQuery, bot: Bot):
    await handle_review(callback, bot, accepted=True)

@review_router.callback_query(F.data.startswith("rejectReview_"))
async def reject_review(callback: CallbackQuery, bot: Bot):
    await handle_review(callback, bot, accepted=False)