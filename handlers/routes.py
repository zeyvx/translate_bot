from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from keyboards.keyboards import main_menu
from aiogram.fsm.context import FSMContext
from handlers.forms import Translate
from os import getenv
from dotenv import load_dotenv
from lara_sdk import Credentials, Translator

router = Router()

load_dotenv()
KEY_ID = getenv("KEY_ID")
KEY_SECRET = getenv("KEY_SECRET")


async def get_answer(text, source, target):
    credentials = Credentials(access_key_id=KEY_ID, access_key_secret=KEY_SECRET)
    translator = Translator(credentials)

    result = translator.translate(text, source=source, target=target)

    return result

@router.message(CommandStart())
async def start(message: Message):
    await message.answer('Добро пожаловать! Выберите режим перевода', reply_markup=main_menu())

@router.message(Command('switch'))
async def switch(message: Message, state: FSMContext):
    await state.clear()
    await message.answer('Выберите режим перевода', reply_markup=main_menu())

@router.callback_query(F.data == 'ru-eng')
async def ru_eng(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await state.update_data(direction = 'ru-eng')
    await state.set_state(Translate.choosen_lang)
    await callback.message.edit_text("Режим перевода: <b>Русский-Английский!</b>\n\nОтправьте любые русские слова для перевода. /switch для смены языка", parse_mode='HTML')

    await callback.answer()

@router.callback_query(F.data == 'eng-ru')
async def eng_ru(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await state.update_data(direction = 'eng-ru')
    await state.set_state(Translate.choosen_lang)
    await callback.message.edit_text("Режим перевода: <b>Английский-Русский!</b>\n\nОтправьте любые английские слова для перевода. /switch для смены языка", parse_mode='HTML')

    await callback.answer()

@router.message(Translate.choosen_lang)
async def translate(message: Message, state: FSMContext):
    data = await state.get_data()
    direction = data.get("direction")

    text = message.text

    if direction == 'ru-eng':
        x = await message.answer(f"Перевожу '{text}' в направлении {direction}")

        result = await get_answer(text, "ru-RU", "en-US")

        await x.edit_text(f"Результат перевода: {result.translation}")

    elif direction == 'eng-ru':
        x = await message.answer(f"Перевожу '{text}' в направлении {direction}")
        
        result = await get_answer(text, "en-US", "ru-RU")

        await x.edit_text(f"Результат перевода: {result.translation}")

@router.callback_query(F.data == 'not_working')
async def not_working(callback: CallbackQuery):
    await callback.answer("В разработке")