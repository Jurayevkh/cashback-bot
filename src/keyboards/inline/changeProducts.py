from aiogram.types import InlineKeyboardMarkup,InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

addProductKeyboard=InlineKeyboardMarkup(inline_keyboard=[

    [InlineKeyboardButton(text="Mahsulot qo'shish ✅", callback_data="add_product")]
    
])

changeProductKeyboard=InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Mahsulot qo'shish ✅", callback_data="add_product"),
        InlineKeyboardButton(text="Mahsulot o'chirish ❌", callback_data="delete_product")
    ]
])

cancelProduct=InlineKeyboardMarkup(inline_keyboard=[

    [InlineKeyboardButton(text="Bekor qilish❌", callback_data="cancel_product")]
    
])

def deleting_keyboard(product_id: int) -> InlineKeyboardMarkup:
    deletingProduct=InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Ha ✅", callback_data=f"yes_{product_id}"),
        InlineKeyboardButton(text="Yo'q ❌", callback_data="no")]
    ])
    return deletingProduct

def get_keyboard(products: list[tuple], page: int = 0) -> InlineKeyboardMarkup:
    ITEMS_PER_PAGE=4
    builder = InlineKeyboardBuilder()
    start = page * ITEMS_PER_PAGE
    end = start + ITEMS_PER_PAGE
    current_products = products[start:end]


    for product in current_products:
         builder.row(
            InlineKeyboardButton(text=product.product_name, callback_data=f"product:{product.id}")
        )

    buttons = []
    if page > 0:
        buttons.append(InlineKeyboardButton(text="⬅️ Ortga", callback_data=f"page:{page - 1}"))
    if end < len(products):
        buttons.append(InlineKeyboardButton(text="Oldinga ➡️", callback_data=f"page:{page + 1}"))
    
    builder.row(*buttons)
    builder.row(InlineKeyboardButton(text="Mahsulot qo'shish ✅", callback_data="add_product"))

    return builder.as_markup()

def get_products(products: list[tuple], sold_id: int, page: int = 0) -> InlineKeyboardMarkup:
    ITEMS_PER_PAGE=4
    builder = InlineKeyboardBuilder()
    start = page * ITEMS_PER_PAGE
    end = start + ITEMS_PER_PAGE
    current_products = products[start:end]


    for product in current_products:
         builder.row(
            InlineKeyboardButton(text=product.product_name, callback_data=f"product_{product.id}_{sold_id}")
        )

    buttons = []
    if page > 0:
        buttons.append(InlineKeyboardButton(text="⬅️ Ortga", callback_data=f"page_{page - 1}_{sold_id}"))
    if end < len(products):
        buttons.append(InlineKeyboardButton(text="Oldinga ➡️", callback_data=f"page_{page + 1}_{sold_id}"))
    
    builder.row(*buttons)
    builder.row(InlineKeyboardButton(text="Boshqa", callback_data=f"other_{sold_id}"))

    return builder.as_markup()