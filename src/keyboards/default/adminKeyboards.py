from aiogram.types import ReplyKeyboardMarkup,KeyboardButton

adminMenu=ReplyKeyboardMarkup(keyboard=[
    [
        KeyboardButton(text="Reklama 📺"),
        KeyboardButton(text="Mahsulotlar 🛍")
    ],
    [
        KeyboardButton(text="Foydalanuvchilar 👤"),
        KeyboardButton(text="Xaridlar 🛒")
    ]
]
,resize_keyboard=True)
