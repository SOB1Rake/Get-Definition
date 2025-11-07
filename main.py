import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
from getdif import getdefinitions
from googletrans import Translator

translator = Translator()

API_TOKEN = "8434705466:AAHBPiGk_nbObSDWuy7Y4B811c9OKcZVZ4k"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


@dp.message(Command("start", "help"))
async def send_welcome(message: Message):
    await message.answer("English bot")


@dp.message()
async def echo_message(message: Message):
    response = len(message.text.split())
    lang = await translator.detect(message.text)

    if response > 1:
        if lang.lang == "en":
            response = await translator.translate(message.text, dest="uz", src="en")
            await message.reply(response.text)
        else:
            response = await translator.translate(message.text, dest="en", src="uz")
            await message.reply(response.text)
    else:
        response = getdefinitions(message.text)
        if "audiofile" in response:
            await message.answer(response["definitions"])
            await message.reply_voice(response["audiofile"])
        else:
            await message.answer(response["definitions"])


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())