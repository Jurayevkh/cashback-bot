from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.fsm.context import FSMContext
from keyboards.inline.languages import languages
from keyboards.default.mainMenu import get_main_menu

import database.requests as request
from database.requests import set_user, update_user_name, update_user_phone
from utils.localization import get_translation
from utils.user_language import get_user_language

commands_router = Router()

@commands_router.message(CommandStart())
async def start_command(message: Message, state: FSMContext):
    user = await request.isUserExists(message.from_user.id)
    
    if user:
        text = get_translation("bot_active", user.language)
        await message.answer(text=text, reply_markup=get_main_menu(user.language))
    else:
        # New user, ask for language selection
        text = get_translation("welcome_message", "uz")  # Default language is Uzbek
        await message.answer(text=text, reply_markup=languages)
        await set_user(message.from_user.id)

@commands_router.callback_query(lambda c: c.data.startswith("lang_"))
async def set_language(callback: CallbackQuery, state: FSMContext):
    lang_code = callback.data.split("_")[1]
    user_id = callback.from_user.id

    # Update user's language in the database
    await request.update_user_language(user_id, lang_code)

    # Check if the user has already provided their name and phone number
    user = await request.isUserExists(user_id)
    if user.name and user.phone_number:
        # User information already exists, show the main menu
        await callback.message.delete()
        await callback.message.answer(get_translation("language_set", lang_code), reply_markup=get_main_menu(lang_code))
    else:
        # Ask for the user's name
        await callback.message.edit_text(get_translation("language_set", lang_code), reply_markup=None)
        await callback.message.answer(get_translation("ask_name", lang_code))
        await state.set_state("ask_name")

@commands_router.message(StateFilter("ask_name"))
async def collect_name(message: Message, state: FSMContext):
    lang = await get_user_language(message.from_user.id)

    # Save the user's name to the database
    await update_user_name(message.from_user.id, message.text)

    # Ask for the user's phone number
    phone_keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=get_translation("send_phone", lang), request_contact=True)]],
        resize_keyboard=True,
    )
    await message.answer(get_translation("ask_phone", lang), reply_markup=phone_keyboard)
    await state.set_state("ask_phone")

@commands_router.message(StateFilter("ask_phone"), F.contact)
async def collect_phone(message: Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_language(user_id)

    # Extract phone number from contact
    phone_number = message.contact.phone_number

    # Save the phone number to the database
    await update_user_phone(user_id, phone_number)
    await state.clear()

    # Confirm completion and show the main menu
    await message.answer(get_translation("data_saved", lang), reply_markup=get_main_menu(lang))

@commands_router.message(Command("lang"))
async def change_language(message: Message):
    lang = await get_user_language(message.from_user.id)
    await message.answer(get_translation("choose_language", lang), reply_markup=languages)