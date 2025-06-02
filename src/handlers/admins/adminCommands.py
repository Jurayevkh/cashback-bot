import asyncio
from aiogram import Router,F,Bot
from aiogram.types import Message
from aiogram.filters import CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext
import database.requests as request
from keyboards.default.adminKeyboards import adminMenu
from filters.admin import AdminFilter

admin_router = Router()
admin_router.message.filter(AdminFilter())

@admin_router.message(CommandStart())
async def admin_start(message: Message):
    await message.reply("Botga xush kelibsiz admin", reply_markup=adminMenu)

@admin_router.message(Command("help"))
async def admin_help(message: Message):
    await message.reply("Botni ishlatish uchun qo'llanma")


# ------ Sending advertisement part -------

@admin_router.message(F.text=="Reklama 📺")
async def get_adPost(message: Message,state:FSMContext):
    await state.set_state("adPost")
    await message.answer(text="Reklama postini yuboring: ")

@admin_router.message(StateFilter("adPost"))
async def send_advertisement(message: Message, state:FSMContext, bot: Bot):
    users = await request.getAll_users()
    for user in users:
        try:
            await bot.copy_message(chat_id=user.user_id, from_chat_id=message.chat.id, message_id=message.message_id)
            await asyncio.sleep(0.05)
        except:
            pass
    await state.clear()
    await message.answer("Reklama yuborildi ✅")

