# IMPORTS
from aiogram import Router, html, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

import app.keyboards as kb

router = Router()


# start
@router.message(CommandStart())
async def command_start_handler(message: Message):
    await message.answer(
        f"""
        Привет, {html.bold(message.from_user.full_name)}!
        Помощь по командам доступна в меню /help
        """,
        reply_markup=kb.menu,
    )


# Контакты
@router.message(F.text == "📟 Контакты")
async def message_contacts_handler(message: Message):
    await message.answer("Выберите способ связи", reply_markup=kb.socials)


## Telegram
@router.message(F.text == "💬 Telegram")
async def message_contacts_telegram_handler(message: Message):
    await message.answer("Telegram для связи: @norteloco", reply_markup=kb.socials)


## Email
@router.message(F.text == "📧 Email")
async def message_contacts_telegram_handler(message: Message):
    await message.answer(
        "Email для связи: norteloco@outlook.com", reply_markup=kb.socials
    )


## GitHub
@router.message(F.text == "💽 GitHub")
async def message_contacts_telegram_handler(message: Message):
    await message.answer(
        f'Профиль GitHub: {html.link("norteloco", "https://github.com/norteloco")}',
        reply_markup=kb.socials,
    )


# В меню
@router.message(F.text == "📃 В меню")
async def message_contacts_menu_handler(message: Message):
    await message.answer("Меню", reply_markup=kb.menu)


# Помощь
@router.message(F.text == "❔ Помощь")
async def message_help_handler(message: Message):
    await message.answer(
        f"""🧾 Всё взаимодействие с ботом осуществляется через меню
в нижней части экрана. Выберите интересующий вас пункт меню и нажмите на него для перехода далее. 
\nВозврат к меню осуществляется с помощью кнопки 'В меню'""",
        reply_markup=kb.menu,
    )


# О боте
@router.message(F.text == "ℹ️ О боте")
async def message_about_handler(message: Message):
    await message.answer(
        f"""Информация об этом боте:
        Версия: 0.2.0
        Автор: @norteloco
        Репозиторий: {html.link("GitHub", "https://github.com/norteloco/norteloco-telegram-bot")}""",
        reply_markup=kb.menu,
    )
