from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command,CommandStart
from keyboards.inline.languages import languages
from keyboards.default.mainMenu import mainMenu

import database.requests as request
from database.requests import set_user


commands_router=Router()

@commands_router.message(CommandStart())
async def start_command(message: Message):
    isExist=await request.set_user(message.from_user.id)
    
    if isExist:
      text=("<b>Salom botga xush kelibsiz 👋</b>"
            "\nIltimos tilni tanlang:")

      await message.answer(text=text, reply_markup=languages)
    else:
       await message.answer("Bot faol ishlamoqda!", reply_markup=mainMenu)

    