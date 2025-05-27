from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command,CommandStart
from keyboards.default.marketsKeyboard import markets

import database.requests as request
from database.requests import set_user


commands_router=Router()

@commands_router.message(CommandStart())
async def start_command(message: Message):
    await request.set_user(message.from_user.id)
    text=("<b>Salom botga xush kelibsiz</b>"
          "\nMahsulotimizni qaysi do'kondan oldingiz?")

    await message.reply(text=text, reply_markup=markets)
