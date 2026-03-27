from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart,Command
from aiogram.types import Message, FSInputFile
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
import asyncio
from aiogram import F
from aiogram.types import Message, FSInputFile

dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(msg:Message):
    await msg.reply("Assalomu Alaykum! Media botga xush kelibsiz")
    await msg.answer("Qoshimcha xabar boshqa media ham yuborishingiz mumkin",ReplyKeyboardMarkup)

@dp.message(F.text=="mina")
async def musiqa_yubor(msg:Message):
    photo1 = FSInputFile("image/mina.png")
    await msg.answer_photo(photo=photo1, caption="Bu minalar rasmi")

@dp.message(Command("menu"))
async def menu_handler(msg: Message):
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Rasm yuborish")],
            [KeyboardButton(text="Audio yuborish")],
            [KeyboardButton(text="Voice yuborish")]
        ],
        resize_keyboard=True
    )
    await msg.answer("menu", reply_markup=keyboard)

@dp.message(F.text=="Rasm yuborish")
async def photo_btn(msg:Message):
    await msg.answer("Rasm yuboring")

@dp.message(F.text=="Audio yuborish")
async def audio_btn(msg:Message):
    await msg.answer("Audio yuboring")

@dp.message(F.text=="Voice yuborish")
async def voice_btn(msg:Message):
    await msg.answer("Voice yuboring")

# 3
@dp.message(F.text)
async def handle_text(msg:Message):
    await msg.answer("Text qabul qilindi")

@dp.message(F.photo)
async def photo_handler(msg:Message):
    await msg.answer("Siz rasm yubordingiz")

@dp.message(F.audio)
async def handle_audio(msg:Message):
    await msg.answer_audio(msg.audio.file_id)

@dp.message(F.voice)
async def handle_voice(msg:Message):
    await msg.answer_voice(msg.voice.file_id)

@dp.message(F.video)
async def handle_video(msg:Message):
    await msg.answer_video(msg.video.file_id)

@dp.message()
async def handle_other(msg:Message):
    await msg.answer("Faqat photo audio voice yoki video yuboring")

async def main():
    bot=Bot(token="8653599303:AAH1DZ0EEA-QYTKu2jRZJiZDDZ7gCKdS9xY")
    
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())