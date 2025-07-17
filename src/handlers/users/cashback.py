import asyncio
import uuid

from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
from keyboards.default.marketsKeyboard import markets
from keyboards.default.mainMenu import get_main_menu
from keyboards.default.payment import get_cancel_keyboard

from data.config import ADMINS
from utils.localization import get_translation
from filters.localized_text import LocalizedTextFilter
import database.requests as request

cashback_router = Router()

message_store = {}

@cashback_router.message(LocalizedTextFilter("get_cashback"))
async def get_cashback(message: Message, state: FSMContext):
    user = await request.getUser_byId(message.from_user.id)
    lang = user.language if user else "uzb"
    await state.set_state("market")
    await message.answer(get_translation("choose_market", lang), reply_markup=markets)

@cashback_router.message(F.text.in_(["Uzum", "Ozon", "Yandex", "Wildberries"]), StateFilter("market"))
async def get_market(message: Message, state: FSMContext):
    user = await request.getUser_byId(message.from_user.id)
    lang = user.language if user else "uzb"

    # Save the selected market in the state
    await state.update_data(market=message.text)

    # Ask the user to send a screenshot of their review
    await message.answer(get_translation("send_screenshot", lang), reply_markup=get_cancel_keyboard(lang))
    await state.set_state("screenshot")

@cashback_router.message(LocalizedTextFilter("cancel"), StateFilter("screenshot"))
async def cancel_screenshot(message: Message, state: FSMContext):
    user = await request.getUser_byId(message.from_user.id)
    lang = user.language if user else "uzb"
    await message.delete()
    await message.answer(get_translation("cancelled", lang), reply_markup=get_main_menu(lang))
    await state.clear()

@cashback_router.message(StateFilter("screenshot"), F.photo)
async def get_screenshot(message: Message, state: FSMContext, bot: Bot):
    user = await request.getUser_byId(message.from_user.id)
    lang = user.language if user else "uzb"

    # Retrieve market from state
    data = await state.get_data()
    market = data.get("market")

    await state.clear()

    unique_id = str(uuid.uuid4())[:8]
    message_store[unique_id] = (message.chat.id, message.from_user.id, market)

    checkKeyboards = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Tekshirildi ✅", callback_data=f"acceptReview_{unique_id}"),
            InlineKeyboardButton(text="Bekor qilish ❌", callback_data=f"rejectReview_{unique_id}"),
        ],
    ])

    for admin in ADMINS:
        await bot.forward_message(chat_id=admin, from_chat_id=message.chat.id, message_id=message.message_id)
        await bot.send_message(chat_id=admin, text=f"Yangi sharh keldi. Market: {market}", reply_markup=checkKeyboards)
        await asyncio.sleep(0.05)
    await message.answer(get_translation("screenshot_received", lang), reply_markup=get_main_menu(lang))

@cashback_router.message(StateFilter("screenshot"))
async def ignore_other_messages(message: Message):
    user = await request.getUser_byId(message.from_user.id)
    lang = user.language if user else "uzb"
    await message.answer(get_translation("not_image", lang))