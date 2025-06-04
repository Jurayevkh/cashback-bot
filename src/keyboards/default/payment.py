from aiogram.types import ReplyKeyboardMarkup,KeyboardButton

withdraw=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Pullarni yechib olish 🏧")]
]
,resize_keyboard=True)

cancel=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Bekor qilish ❌")]
],
resize_keyboard=True)