from aiogram.types import ReplyKeyboardMarkup,KeyboardButton

withdraw=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Pullarni yechish 🏧")]
]
,resize_keyboard=True)

cancel=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Bekor qilish ❌")]
],
resize_keyboard=True)

checkCard=ReplyKeyboardMarkup(keyboard=[
    [
        KeyboardButton(text="Ha ✅"),
        KeyboardButton(text="Yo'q ❌")
    ],
]
,resize_keyboard=True)