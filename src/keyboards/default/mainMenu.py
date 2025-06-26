from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from utils.localization import get_translation

def get_main_menu(lang: str) -> ReplyKeyboardMarkup:
   
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=get_translation("get_cashback", lang)),
                KeyboardButton(text=get_translation("my_account", lang))
            ],
        ],
        resize_keyboard=True
    )