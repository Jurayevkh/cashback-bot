from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery
from ..users.cashback import message_store
import database.requests as request
import logging
from utils.localization import get_translation
from utils.user_language import get_user_language
from keyboards.inline.changeProducts import get_products

logger = logging.getLogger(__name__)

review_router = Router()
CASHBACK_AMOUNT = 10000  

async def handle_review(callback: CallbackQuery, bot: Bot, accepted: bool):
    if "_" not in callback.data:
        await callback.answer("Noto'g'ri formatdagi callback ma'lumotlari.", show_alert=True)
        return

    unique_id = callback.data.split("_")[1]

    if unique_id not in message_store:
        await callback.answer("Izoh topilmadi yoki allaqachon qabul qilingan/rejected.", show_alert=True)
        return

    sender_chat_id, sender_user_id, market = message_store.pop(unique_id)
    lang_sender = await get_user_language(sender_user_id)

    if accepted:
        await bot.send_message(
            chat_id=sender_user_id,
            text=get_translation("review_accepted", lang_sender).format(amount=CASHBACK_AMOUNT)
        )
        user = await request.getUser_byId(sender_user_id)
        soldProduct = await request.addSoldProduct(user.user_id, user.name, user.phone_number, market=market)
        
        products=await request.getAll_products()
        await callback.message.edit_text("Izoh qabul qilindi ✅\n\nBu qaysi mahsulot?", reply_markup=get_products(products,soldProduct.id))
        await request.update_cashback_sum(sender_user_id, CASHBACK_AMOUNT, "add")
        logger.info(f"Review accepted for user_id: {sender_user_id}")
    else:
        await bot.send_message(
            chat_id=sender_user_id,
            text=get_translation("review_rejected", lang_sender)
        )
        await callback.message.edit_text("Izoh qabul qilinmadi ❌")
        logger.info(f"Review rejected for user_id: {sender_user_id}")


@review_router.callback_query(F.data.startswith("page_"))
async def paginate_products(callback: CallbackQuery):
    products=await request.getAll_products()
    page = int(callback.data.split("_")[1])
    sold_id = int(callback.data.split("_")[2])
    print(f"Sold id: {sold_id}")
    print(f"Page: {page}")
    keyboard = get_products(products,sold_id, page)

    await callback.message.edit_reply_markup(reply_markup=keyboard)
    await callback.answer() 

@review_router.callback_query(F.data.startswith("product_"))
async def get_product(callback:CallbackQuery):
    product_id=int(callback.data.split("_")[1])
    sold_id = int(callback.data.split("_")[2])
    product=await request.getProduct_byId(product_id)
    await request.update_sold_product_name(sold_id, product.product_name)  
    await callback.message.edit_text(text=f"{product.product_name}")

@review_router.callback_query(F.data.startswith("other"))
async def other_products(callback: CallbackQuery):
    sold_id = int(callback.data.split("_")[1])
    await request.update_sold_product_name(sold_id, "Boshqa")
    await callback.message.edit_text(text="Boshqa mahsulot tanlandi.")

@review_router.callback_query(F.data.startswith("acceptReview_"))
async def accept_review(callback: CallbackQuery, bot: Bot):
    await handle_review(callback, bot, accepted=True)

@review_router.callback_query(F.data.startswith("rejectReview_"))
async def reject_review(callback: CallbackQuery, bot: Bot):
    await handle_review(callback, bot, accepted=False)