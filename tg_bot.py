from aiogram import Bot,Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
import asyncio

BOT_TOKEN = "9140974047:AAExSj-WZjWVxJda0ZY25r8QppbFBOCLf_Y"

bot = Bot(BOT_TOKEN)

dp = Dispatcher()

@dp.message(Command("start"))
async def say_hello(message):
    await message.answer("hello!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__" :
    asyncio.run(main())