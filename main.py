import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from handler import setup_message_router

API_TOKEN = "8351753020:AAE8bueZpNh4nypwXgqtbOdTCFKqWOzj3sc"
bot = Bot(token=API_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)


async def on_startup(dispatcher: Dispatcher):
    await bot.send_message(chat_id="1707418028",
                           text="Bot ishga tushdi")


async def main():
    handler_router = setup_message_router()
    dp.include_router(handler_router)

    await bot.delete_webhook(drop_pending_updates=True)

    await on_startup(dp)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
