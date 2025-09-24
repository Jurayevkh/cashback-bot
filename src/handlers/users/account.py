import re
import asyncio
import uuid

from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
import database.requests as request
from keyboards.default.payment import get_cancel_keyboard, get_check_card_keyboard, get_withdraw_keyboard
from keyboards.default.mainMenu import get_main_menu

from data.config import ADMINS
from utils.localization import get_translation
from filters.localized_text import LocalizedTextFilter, get_user_language

account_router = Router()
card_regex = re.compile(r"^\d{4}[\s\-]?\d{4}[\s\-]?\d{4}[\s\-]?\d{4}$")

message_store = {}

@account_router.message(LocalizedTextFilter("my_account"))
async def get_account(message: Message):
    lang = await get_user_language(message.from_user.id)
    user = await request.getUser_byId(message.from_user.id)
    account_balance = user.cashback_sum if user else 0
    process_money = user.process_money if user else 0

    # Format the numbers with periods as thousand separators
    formatted_balance = f"{account_balance:,.2f}".replace(",", ".")
    formatted_process_money = f"{process_money:,.2f}".replace(",", ".")

    if account_balance <= 0:
        text = get_translation("account_balance", lang).format(amount=formatted_balance)
        if process_money > 0:
            text += "\n" + get_translation("process_money", lang).format(amount=formatted_process_money)
        await message.answer(text=text)
    else:
        text = get_translation("account_balance", lang).format(amount=formatted_balance)
        if process_money > 0:
            text += "\n" + get_translation("process_money", lang).format(amount=formatted_process_money)
        await message.answer(text=text, reply_markup=get_withdraw_keyboard(lang))


@account_router.message(LocalizedTextFilter("withdraw_money"))
async def withdraw_money(message: Message, state: FSMContext):
    lang = await get_user_language(message.from_user.id)
    await state.set_state("card_number")
    await message.answer(get_translation("enter_card", lang), reply_markup=get_cancel_keyboard(lang))

@account_router.message(LocalizedTextFilter("cancel"), StateFilter("card_number"))
async def cancel_withdrawing(message: Message, state: FSMContext):
    lang = await get_user_language(message.from_user.id)
    await message.delete()
    await message.answer(get_translation("cancelled", lang), reply_markup=get_main_menu(lang))
    await state.clear()

@account_router.message(F.text.func(lambda text: re.fullmatch(card_regex, text)), StateFilter("card_number"))
async def get_card_number(message: Message, state: FSMContext):
    lang = await get_user_language(message.from_user.id)
    if re.fullmatch(card_regex, message.text):
        await message.answer(get_translation("confirm_card", lang).format(card=message.text), reply_markup=get_check_card_keyboard(lang))
        await state.update_data(card_number=message.text)

@account_router.message(LocalizedTextFilter("confirm"))
async def confirm_card(message: Message, state: FSMContext, bot: Bot):
    lang = await get_user_language(message.from_user.id)
    data = await state.get_data()
    card_number = data.get("card_number")
    user = await request.getUser_byId(message.from_user.id)

    await message.delete()
    await state.clear()

    unique_id = str(uuid.uuid4())[:8]
    message_store[unique_id] = (message.chat.id, message.from_user.id)

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ To'landi", callback_data=f"accept_{unique_id}"),
             InlineKeyboardButton(text="❌ Bekor qilish", callback_data=f"reject_{unique_id}"),
            ],
        ]
    )
    for admin in ADMINS:
        text = f"""<a href=\"tg://user?id={message.from_user.id}\">{message.from_user.full_name}</a> {user.cashback_sum} so'm keshbek olmoqchi.\nKarta raqam: {card_number}"""
        await bot.send_message(chat_id=admin, text=text, reply_markup=keyboard)
        await asyncio.sleep(0.05)
    await message.answer(get_translation("cashback_processing", lang).format(card=card_number), reply_markup=get_main_menu(lang))
    await request.update_cashback_sum(message.from_user.id, user.cashback_sum, "process_money")

@account_router.message(LocalizedTextFilter("decline"))
async def decline_card(message: Message, state: FSMContext):
    lang = await get_user_language(message.from_user.id)
    await message.delete()
    await message.answer(get_translation("cancelled", lang), reply_markup=get_main_menu(lang))
    await state.clear()

@account_router.message(StateFilter("card_number"))
async def other_messages(message: Message):
    lang = await get_user_language(message.from_user.id)
    await message.answer(get_translation("invalid_card", lang))
