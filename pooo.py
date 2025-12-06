import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "8269858722:AAE9CFjIjc44-xW5r3RYQdpIPMQEdQC7IbM"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("а")

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = """
/start - старт
/hi - хай
/help - хелп
    """
    await message.answer(help_text) 

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())