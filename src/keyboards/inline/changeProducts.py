from aiogram.types import InlineKeyboardMarkup,InlineKeyboardButton

addProductKeyboard=InlineKeyboardMarkup(inline_keyboard=[

    [InlineKeyboardButton(text="Mahsulot qo'shish ✅", callback_data="add_product")]
    
])

changeProductKeyboard=InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Mahsulot qo'shish ✅", callback_data="add_product"),
        InlineKeyboardButton(text="Mahsulot o'chirish ❌", callback_data="delete_product")
    ]
])