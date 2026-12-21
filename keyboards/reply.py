from threading import main_thread

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📚 Kurslar"), KeyboardButton(text="📞️ Biz haqimizda")],
        [KeyboardButton(text="📞 Aloqa")]
    ],
    resize_keyboard=True,
    input_field_placeholder="Bo'limni tanlang",
)