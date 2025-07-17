import asyncio
import logging
import pandas as pd
from aiogram import Router, F, Bot
from aiogram.types import Message, FSInputFile
from aiogram.filters import CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext
import database.requests as request
from keyboards.default.adminKeyboards import adminMenu
from filters.admin import AdminFilter

logger = logging.getLogger(__name__)

admin_router = Router()
admin_router.message.filter(AdminFilter())

AD_POST_PROMPT = "Reklama postini yuboring:"
AD_SENT_CONFIRMATION = "Reklama yuborildi ✅"
BATCH_SIZE = 20
DELAY_BETWEEN_BATCHES = 1.0

@admin_router.message(CommandStart())
async def admin_start(message: Message) -> None:
    await message.reply("Botga xush kelibsiz admin", reply_markup=adminMenu)

@admin_router.message(Command("help"))
async def admin_help(message: Message) -> None:
    await message.reply("Botni ishlatish uchun qo'llanma")

@admin_router.message(F.text == "Reklama 📺")
async def get_adPost(message: Message, state: FSMContext) -> None:
    await state.set_state("adPost")
    await message.answer(text=AD_POST_PROMPT)

@admin_router.message(StateFilter("adPost"))
async def send_advertisement(message: Message, state: FSMContext, bot: Bot) -> None:
    failed_users = []
    users = await request.getAll_users()
    for i in range(0, len(users), BATCH_SIZE):
        batch = users[i:i + BATCH_SIZE]
        for user in batch:
            try:
                await bot.copy_message(chat_id=user.user_id, from_chat_id=message.chat.id, message_id=message.message_id)
            except Exception as e:
                logger.error(f"Failed to send advertisement to user_id {user.user_id}: {e}")
                failed_users.append(user.user_id)
        await asyncio.sleep(DELAY_BETWEEN_BATCHES)
    await state.clear()
    if failed_users:
        await message.answer(f"{AD_SENT_CONFIRMATION}. Ammo quyidagi foydalanuvchilarga yuborilmadi: {', '.join(map(str, failed_users))}")
    else:
        await message.answer(AD_SENT_CONFIRMATION)

@admin_router.message(Command("users"))
async def send_users_excel(message: Message, bot: Bot) -> None:
    try:
        # Fetch all users from the database
        users = await request.getAll_users()

        # Prepare data for the Excel file
        data = [{"User ID": user.user_id,"Ism":user.name ,"Telefon":user.phone_number ,"Til": user.language, "Keshbek": user.cashback_sum} for user in users]
        df = pd.DataFrame(data)

        # Save the Excel file temporarily
        file_path = "/tmp/users.xlsx"
        df.to_excel(file_path, index=False)

        # Send the Excel file as a reply
        excel_file = FSInputFile(file_path)
        await bot.send_document(chat_id=message.chat.id, document=excel_file, caption="Foydalanuvchilar ro'yxati")

    except Exception as e:
        logger.error(f"Failed to generate or send the Excel file: {e}")
        await message.reply("Foydalanuvchilar ro'yxatini yuborishda xatolik yuz berdi.")

@admin_router.message(Command("sold"))
async def send_sold_products(message: Message, bot: Bot) -> None:
    try:
        sold_products = await request.getAll_soldProducts()

        data = [{"Mahsulot":sp.product_name, "User ID": sp.user_id, "Xaridor":sp.user_name ,"Telefon": sp.phone, "Do'kon": sp.market} for sp in sold_products]
        df = pd.DataFrame(data)

        # Save the Excel file temporarily
        file_path = "/tmp/sold_products.xlsx"
        df.to_excel(file_path, index=False)

        # Send the Excel file as a reply
        excel_file = FSInputFile(file_path)
        await bot.send_document(chat_id=message.chat.id, document=excel_file, caption="Sotilgan mahsulotlar ro'yxati")

    except Exception as e:
        logger.error(f"Failed to generate or send the sold products Excel file: {e}")
        await message.reply("Sotilgan mahsulotlar ro'yxatini yuborishda xatolik yuz berdi.")
