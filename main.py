import logging
import asyncio
<<<<<<< HEAD
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import start, media
dp = Dispatcher()

=======

from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from datetime import datetime
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()

IMAGE = "https://img.magnific.com/premium-photo/young-beautiful-blonde-woman-wearing-casual-sweater-red-isolated-background-approving-doing-positive-gesture-with-hand-thumbs-up-smiling-happy-success-winner-gesture_839833-36508.jpg"


@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu alaykum")


@dp.message(Command("help"))
async def command_help(message: Message):
    await message.reply("Salom sizga nima yordam bera olaman")

@dp.message(Command("about"))
async def command_about(message: Message):
    await message.answer("Salom! Mening ismim Nodira. Men hozir Zamin Xalqaro maktabida o'qiyman")

@dp.message(Command("time"))
async def command_time(message: Message):
    sana = datetime.now().strftime("%Y-%m-%d")
    vaqt = datetime.now().strftime("%-%M-%S")
    await message.answer(f"Hozir: {sana}\n vaqt: {vaqt}")

@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption="Zo'rrr")


@dp.message(F.text)
async def get_text(message: Message):
    if message.text[0].isdigit():
        code = eval(message.text)
        await message.answer(f"{message.text} = {code}")
    elif message.text.lower() == "salom":
        await message.reply("Va alaykum assalom")

>>>>>>> 3a2ff71f7aa396658d5a8bd43867a107d8d48a7c

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_routers(
        start.router,
        media.router
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())

