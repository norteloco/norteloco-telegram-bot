# IMPORTS
from aiogram import Router, html
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

router = Router()


# /start
@router.message(CommandStart())
async def command_start_handler(message: Message):
    await message.answer(
        f"""
        Привет, {html.bold(message.from_user.full_name)}!
        Помощь по командам доступна в меню /help
        """
    )


# /help
@router.message(Command("help"))
async def command_help_handler(message: Message):
    """
    Обработчик получает сообщение по команде `/help`
    """
    await message.reply(
        f"""
        Помощь по командам бота:
        /start - запустить бота
        /socials - ссылки для связи
        /help - помощь 
        /about - информация о боте
        """
    )


# /socials
@router.message(Command("socials"))
async def command_socials_handler(message: Message):
    """
    Обработчик получает сообщение по команде `/socials`
    """
    await message.reply(
        f"""
        Ссылки для связи с автором:
        site: {html.link("GitHub Pages", "https://norteloco.github.io")}
        telegram: @norteloco
        email: norteloco@outlook.com
        """
    )


# /about
@router.message(Command("about"))
async def command_about_handler(message: Message):
    """
    Обработчик получает сообщение по команде `/about`
    """
    await message.reply(
        f"""
        Telegram-бот за авторством @norteloco
        Версия: 0.1.0
        """
    )
