import asyncio
import logging

from aiogram import Bot,Dispatcher
from environs import Env
from aiogram import types


env=Env()
env.read_env()

bot = Bot(token=env.str("BOT_TOKEN"))

dp = Dispatcher()

@dp.message(lambda message: message.chat.type == "private" and message.text == "salom")
async def salom(message: types.Message):
    text = "Qalesan Jgar!👍"
    await message.answer(text)

@dp.message(lambda message: message.chat.type == "private" and message.text.isdigit())
async def num(message: types.Message):
    text = "Hay bu raqamku!😂"
    await message.answer(text)

@dp.message(lambda message: message.chat.type == "private")
async def echo(message: types.Message):
    text = "Hech nimani tushunmadim!"
    chat_id = message.chat.id
    await bot.send_message(chat_id=chat_id, text=text)

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

asyncio.run(main())