from aiogram import Dispatcher, Bot, types, F
import asyncio
from aiogram.filters import CommandStart
from aiogram.types import Message, FSInputFile
from deep_translator import GoogleTranslator
from gtts import gTTS

bot = Bot(token='8243757610:AAGqy2CkXY7RlAbo9p3h8S2-bFkmvuJLD7M')
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(msg: Message):
    await msg.answer(f"Assalomu aleykum {msg.from_user.full_name}\nTranslate botga xush kelibsiz")
    await msg.answer("Matn yuboring, men uni Ingliz va Turk tillariga tarjima qilib beraman!")

@dp.message(F.text)
async def do_translate(msg: Message):
    try:
        en_text = GoogleTranslator(source="auto", target="en").translate(msg.text)
        en_tts = gTTS(text=en_text, lang='en')
        en_tts.save('en.mp3')
        
        await msg.answer(f" English")
        await msg.answer_voice(voice=FSInputFile('en.mp3'))

        tr_text = GoogleTranslator(source="auto", target="tr").translate(msg.text)
        tr_tts = gTTS(text=tr_text, lang='tr')
        tr_tts.save('tr.mp3')
        
        await msg.answer(f" Turkcha")
        await msg.answer_voice(voice=FSInputFile('tr.mp3'))

    except Exception as e:
        await msg.answer(f"Xatolik yuz berdi: {e}")

async def main():
    print('Bot is starting...')
    await dp.start_polling(bot)

if __name__== 'main':
    asyncio.run(main())