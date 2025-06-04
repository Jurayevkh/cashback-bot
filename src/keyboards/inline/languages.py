from aiogram.types import InlineKeyboardMarkup,InlineKeyboardButton

languages=InlineKeyboardMarkup(inline_keyboard=[
    [
    InlineKeyboardButton(text="O'zbek 🇺🇿", callback_data="lang_uzb"),
    InlineKeyboardButton(text="Русский 🇷🇺", callback_data="lang_rus"),
    InlineKeyboardButton(text="English 🇺🇸", callback_data="lang_eng")
    ],
])