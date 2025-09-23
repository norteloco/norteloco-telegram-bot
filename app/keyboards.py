from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📟 Контакты")],
        [KeyboardButton(text="❔ Помощь"), KeyboardButton(text="ℹ️ О боте")],
    ],
    resize_keyboard=True,
    input_field_placeholder="Сделайте свой выбор",
)

socials = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💬 Telegram")],
        [KeyboardButton(text="📧 Email")],
        [KeyboardButton(text="💽 GitHub")],
        [KeyboardButton(text="📃 В меню")],
    ],
    resize_keyboard=True,
    input_field_placeholder="Сделайте свой выбор",
)
