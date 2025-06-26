from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from utils.localization import get_translation

def get_withdraw_keyboard(lang: str) -> ReplyKeyboardMarkup:
    
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=get_translation("withdraw_money", lang))]
        ],
        resize_keyboard=True
    )

def get_cancel_keyboard(lang: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=get_translation("cancel", lang))]
        ],
        resize_keyboard=True
    )

def get_check_card_keyboard(lang: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=get_translation("confirm", lang)),
                KeyboardButton(text=get_translation("decline", lang))
            ],
        ],
        resize_keyboard=True
    )