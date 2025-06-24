from aiogram import Bot
from aiogram.types import BotCommand

async def set_bot_commands(bot: Bot):
        commands=[
            BotCommand(command="start", description="Botni ishga tushurish"),
            BotCommand(command="help",description="Yordam"),
            BotCommand(command="users", description="Foydalanuvchilar ro'yxati"),
            BotCommand(command="products", description="Mahsulotlar ro'yxati"),
        ]

        await bot.set_my_commands(commands)