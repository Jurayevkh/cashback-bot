from aiogram.filters import BaseFilter
from aiogram.types import Message
from utils.localization import get_translation
from utils.user_language import get_user_language

class LocalizedTextFilter(BaseFilter):
    def __init__(self, key: str):
        self.key = key

    async def __call__(self, message: Message) -> bool:
        lang = await get_user_language(message.from_user.id)
        expected_text = get_translation(self.key, lang)
        return message.text == expected_text
