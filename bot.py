import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart

# ВСТАВЬ СЮДА СВОЙ ТОКЕН (вместо ТВОЙ_НОВЫЙ_ТОКЕН)
BOT_TOKEN = "9153312996:AAFJlstWLz-QGg8I8dR6S0fF4zJaXxcNgZo"





# Ссылки на мини-приложения
MINI_APPS = {
    "RubUP": "https://t.me/rubup_bot/app",
    "GiftSpinner": "https://t.me/giftspinner_bot/app",
    "Starscase": "https://t.me/starscase_bot/app",
}

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=name, url=url)] for name, url in MINI_APPS.items()
    ])
    await message.answer("Выбери мини-приложение (откроется официальная версия):", reply_markup=kb)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
