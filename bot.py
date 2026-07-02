import asyncio
from email.mime import message
import random

from aiogram import Bot, Dispatcher, types
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command

TOKEN = "YOUR_BOT_TOKEN_HERE"

PREDICTIONS = [
    "Звезды говорят — определенно ДА! (Но это не точно)",
    "Звезды говорят — скорее ДА!",
    "Звезды говорят — скорее НЕТ!",
    "Звезды говорят — определенно НЕТ! (Но это не точно)",
]


def get_prediction() -> str:
    return random.choice(PREDICTIONS)


async def start_handler(message: types.Message) -> None:
    await message.answer(
        "Привет! Я вижу твое будущее. Задай мне любой вопрос, на который можно ответить \"Да\" или \"Нет\", а потом введи команду /predict"
    )


async def predict_handler(message: types.Message) -> None:
    await message.answer(get_prediction())

    
async def fallback_handler(message: types.Message) -> None:
    if not message.text or not message.text.endswith("?"):
        await message.answer("Хм, это не похоже на вопрос. Напиши /predict, чтобы узнать судьбу!")


def create_dispatcher() -> Dispatcher:
    dp = Dispatcher()
    dp.message.register(start_handler, Command("start"))
    dp.message.register(predict_handler, Command("predict"))
    dp.message.register(fallback_handler)
    return dp


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = create_dispatcher()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
