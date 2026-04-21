from aiogram.fsm.state import State, StatesGroup
from aiogram.filters.command import Command
from aiogram import types, F, Router, Bot
from aiogram.fsm.context import FSMContext
from gemini import Gemini
import os
import logging

router = Router()


class FoodAnalyze(StatesGroup):
    waiting_for_photo = State()


@router.message(Command("analyze"))
async def analyze(message: types.Message, state: FSMContext):
    await message.answer("Пришлите пожалуйста фото этикетки")
    await state.set_state(FoodAnalyze.waiting_for_photo)


@router.message(FoodAnalyze.waiting_for_photo, F.photo)
async def process_photo(message: types.Message, state: FSMContext, bot: Bot):
    await state.clear()
    photo = message.photo[-1]
    filepath = f"downloads/{photo.file_id}.jpg"
    await bot.download(photo, filepath)
    gemini_agent = Gemini(filepath)
    await message.reply("Вижу фото! Начинаю анализ")
    try:
        response = await gemini_agent.get_info()
        for answer in response:
            await message.reply(answer, parse_mode="Markdown")
    except Exception as ex:
        if "429" in str(ex):
            await message.reply(
                "Лимит запросов превышен! Пожалуйста, обратитесь к боту позже"
            )
        elif "503" in str(ex):
            await message.reply(
                "Слишком много запросов к серверу. Пожалуйста попробуйте позже"
            )
        else:
            await message.reply(
                "На ваш запрос произошла непредвиденная ошибка! Повторите запрос позже"
            )
        logging.error(str(ex))
    finally:
        os.remove(filepath)


@router.message(FoodAnalyze.waiting_for_photo, Command("stop_analyze"))
async def stop_analyze_photo(message: types.Message, state: FSMContext):
    await message.answer("Заканчиваю анализ!")
    await state.clear()
    await message.answer("Анализ окончен!")


@router.message(FoodAnalyze.waiting_for_photo)
async def not_a_photo(message: types.Message):
    await message.answer("Пожалуйста, пришлите фото!")
