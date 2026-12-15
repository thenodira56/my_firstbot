import os
import logging
import asyncio

from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()

IMAGE=IMAGE = "https://img.magnific.com/premium-photo/young-beautiful-blonde-woman-wearing-casual-sweater-red-isolated-background-approving-doing-positive-gesture-with-hand-thumbs-up-smiling-happy-success-winner-gesture_839833-36508.jpg"


@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalom alaylum")


@dp.message(F.text)
async def get_text(message: Message):
    if message.text.lower == "Salom":
        await message.reply("Salom, qandaysiz")
    elif message.text.lower() == "hi":
        await message.reply("Hi 👋")
    elif message.text == "axmoq":
        await message.reply(f"o'zing axmoqsan jinniii {message.from_user.first_name}😡😡🤨🙄")


@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption="zo'rrr")

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())