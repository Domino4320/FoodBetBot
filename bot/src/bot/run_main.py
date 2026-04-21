from aiogram import Bot, Dispatcher
import logging
import asyncio
from dotenv import load_dotenv
import os
from handlers.food_analyze_handler import router as food_analyze_router
from handlers.base_commands_handler import router as base_commands_router


async def main():
    logging.basicConfig(level=logging.INFO)
    load_dotenv()
    bot = Bot(token=os.getenv("BOT_TOKEN"))
    dp = Dispatcher()
    dp.include_router(food_analyze_router)
    dp.include_router(base_commands_router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
