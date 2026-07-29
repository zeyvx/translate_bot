from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='Русский - Английский', callback_data='ru-eng'), InlineKeyboardButton(text='Английский - Русский', callback_data='eng-ru')],
        [InlineKeyboardButton(text='Скоро', callback_data='not_working')]
    ])

    return keyboard