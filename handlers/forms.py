from aiogram.fsm.state import State, StatesGroup

class Translate(StatesGroup):
    choosen_lang = State()