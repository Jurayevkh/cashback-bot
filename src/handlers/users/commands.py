from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command,CommandStart

import database.requests as request
from database.requests import set_user


commands_router=Router()

@commands_router.message(CommandStart())
async def start_command(message: Message):
    await request.set_user(message.from_user.id)
    await message.reply("<b>Salom botga xush kelibsiz</b>")
