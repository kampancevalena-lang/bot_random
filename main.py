import os
import random
import asyncio
from aiogram import Bot, Dispatcher, types, F
from dotenv import load_dotenv
from aiogram.filters import Command

# Настройка
load_dotenv()
API_TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=API_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"Привет! Напиши мне несколько вариантов через запятую, и я выберу один из них! 🎲"
    )


@dp.message()
async def process_choice(message: types.Message):
    options_text = message.text
    options_list = options_text.split(",")
    winner = random.choice(options_list)
    await message.answer(f"Мой вердикт: {winner.strip()}! 🎲")


async def main():
    print("Бот запущен и готов! (Февраль 2026)")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Бот выключен")
