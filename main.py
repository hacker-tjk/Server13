import logging
from aiogram import Bot, Dispatcher, executor
from handlers import register_handlers

# ТОКЕН ОТ @BotFather
TOKEN = "8505740315:AAHF0_gJXf8z_DRWN3TbOg3ofyoIShIJguA"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

register_handlers(dp)

if __name__ == '__main__':
    print("--- AI IMAGE HD ЗАПУЩЕН ---")
    executor.start_polling(dp, skip_updates=True)
