from aiogram import Bot,Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
import asyncio
from os import getenv
from dotenv import load_dotenv
load_dotenv()

TOKEN = getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN not found. Check your .env file.")

bot = Bot(TOKEN)

dp = Dispatcher()

@dp.message(Command("start"))
async def say_hello(message):
    await message.answer("hello!")

@dp.message(Command("say_goodbye"))
async def say_goodbye(message):
    await message.answer("goodbye!")

async def main():
    print("bot started")
    await dp.start_polling(bot)

if __name__ == "__main__" :
    asyncio.run(main())