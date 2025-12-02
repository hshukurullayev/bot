# online kiyim dokoni(clothing store)
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    Message, 
    FSInputFile,
    ReplyKeyboardMarkup, 
    KeyboardButton, 
    ReplyKeyboardRemove
)
from aiogram.filters import Command,CommandStart

TOKEN = "8260071024:AAHdTZ-9t40KtSrkiyJ-ws2pUlxyl1MWOY4"

bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(m:Message):
    await m.answer(f"{m.from_user.full_name}, Assalomu Alaykum botga xush kelibsiz bu bot kiyim dokoni ",reply_markup=menu)
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="klasicheskiy"), KeyboardButton(text="spartivniy")],
        [KeyboardButton(text="over size"), KeyboardButton(text="pol klasika")],
        [KeyboardButton(text="chegirmadagilar"), KeyboardButton(text="mejikskiy stil")],
    ],
    resize_keyboard=True
)

klasic = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Olasizmi"), KeyboardButton(text="orqaga")],
    ],
    resize_keyboard=True
)

olishi = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Locatsiya yuborish", request_location=True),KeyboardButton(text="Telefon raqamini yuborish", request_contact=True)],
        [KeyboardButton(text="orqaga"),],
    ],
    resize_keyboard=True)
@dp .message(F.text=='orqaga')
async def send_back(message:Message):
    await message.answer("asosiy menu",reply_markup=menu)
@dp.message(F.text == "Olasizmi")
async def send_olish(message: Message):
    await message.answer("Locatsiya yoki telefon raqamingizni yuboring!", reply_markup=olishi)
@dp.message(F.text == "orqaga")
async def send_back(message: Message):
    await message.answer("Asosiy menyu", reply_markup=menu)


@dp.message(F.text == "klasicheskiy")
async def klasicheskiy_handler(m: Message):
    await m.answer("Siz *klasicheskiy* kiyim tanladingiz")
    photo = "https://images.uzum.uz/cunlj06i4n324lra7dl0/original.jpg"
    await m.answer_photo(photo, caption="Narxi: 150.000 UZS", reply_markup=klasic)

@dp.message(F.text == "spartivniy")
async def spartivniy_handler(m: Message):
    await m.answer("Siz *spartivniy* kiyim tanladingiz")
    photo = "https://images.uzum.uz/d29i3nb4eu2ok713akcg/original.jpg"
    await m.answer_photo(photo, caption="Narxi: 140.000 UZS", reply_markup=klasic)

@dp.message(F.text == "over size")
async def oversize_handler(m: Message):
    await m.answer("Siz *over size* kiyim tanladingiz")
    photo = "https://www.rdklu.com/cdn/shop/files/13_cd87d64f-ec69-4c64-b0d5-7c626f0e8370.jpg?v=1743845877"
    await m.answer_photo(photo, caption="Narxi: 130.000 UZS", reply_markup=klasic)
@dp.message(F.text == "pol klasika")
async def polklasika_handler(m: Message):
    await m.answer("Siz *pol klasika* kiyim tanladingiz")
    photo = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQk_DW-1KhiXzOjUOe4H0L9v9xCO7SMlMXAcw&s"
    await m.answer_photo(photo, caption="Narxi: 170.000 UZS", reply_markup=klasic)
@dp.message(F.text == "chegirmadagilar")
async def chegirma_handler(m: Message):
    await m.answer("Siz *chegirmadagilar* kiyim tanladingiz")
    photo = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQMTbC3SNBOBZRL-q7Nj4ir3Qg_0iPK2Hww8w&s"
    await m.answer_photo(photo, caption="Rasprodaja narxi: 180.000 UZS", reply_markup=klasic)
@dp.message(F.text == "mejikskiy stil")
async def mexik_handler(m: Message):
    await m.answer("Siz *mejikskiy stil* bonuslarida kiyim tanladingiz")
    photo="https://ir.ozone.ru/s3/multimedia-1-w/w500/6960508484.jpg"
    await m.answer_photo(photo, caption="Narxi: 180.000 UZS", reply_markup=klasic)
async def main():
    print("Bot started")
    await dp.start_polling(bot)
if __name__=="__main__":
    asyncio.run(main())