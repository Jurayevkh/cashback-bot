from aiogram.types import ReplyKeyboardMarkup,KeyboardButton

markets=ReplyKeyboardMarkup(keyboard=[
    [
        KeyboardButton(text="Uzum"),
        KeyboardButton(text="Yandex")
    ],
    [
        KeyboardButton(text="Ozon"),
        KeyboardButton(text="Wildberries")
    ]
]
,resize_keyboard=True)