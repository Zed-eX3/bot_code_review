import os
import asyncio
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from aiogram.client.session.aiohttp import AiohttpSession
from app.handlers.router import router

async def main():
    load_dotenv()
    session = AiohttpSession(proxy=os.getenv("PROXY") or None)
    bot = Bot(token=os.getenv("TOKEN_BOT"), session=session)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
