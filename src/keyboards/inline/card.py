from aiogram.types import InlineKeyboardMarkup,InlineKeyboardButton

checkCard=InlineKeyboardMarkup(inline_keyboard=[
    [
    InlineKeyboardButton(text="Ha ✅", callback_data="confirm"),
    InlineKeyboardButton(text="Yo'q ❌", callback_data="decline"),
    ],
])