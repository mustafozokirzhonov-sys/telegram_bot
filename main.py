import aiogram
from aiogram import Bot , Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from os import getenv # to get token from .env file
from dotenv import load_dotenv

load_dotenv()
TOKEN = getenv("BOT_TOKEN")

import asyncio

bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message:Message):
    await message.answer(f"Hello {message.from_user.first_name}")

@dp.message()
async def text(message:Message):
    await message.answer(f"i will show this {message.text} on the screen")

async def main():
    print("hello")
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

