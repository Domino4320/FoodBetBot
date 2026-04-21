from aiogram.filters.command import Command
from aiogram import types, Router

router = Router()


@router.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! Это бот помогающий анализировать продукты по их этикеткам. Чтобы узнать как со мной работать напиши команду /help"
    )


@router.message(Command("help"))
async def help(message: types.Message):
    await message.answer(
        "Чтобы начать анализ этикетки пропишите /analyze и пришли фотографию с этикеткой"
    )
