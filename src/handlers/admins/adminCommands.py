from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from filters.admin import AdminFilter

admin_router = Router()
admin_router.message.filter(AdminFilter())

@admin_router.message(CommandStart())
async def admin_start(message: Message):
    await message.reply("Botga xush kelibsiz admin")

@admin_router.message(Command("help"))
async def admin_help(message: Message):
    await message.reply("Botni ishlatish uchun qo'llanma")