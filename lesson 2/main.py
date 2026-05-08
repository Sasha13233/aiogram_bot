import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Bot
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.types import FSInputFile
import os
from config import TOKEN




bot = Bot(token=TOKEN)
dp = Dispatcher()


subscribers = set() #чтобы создать пустое множество

async def notifier():
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, "Ваше стандартное сообщение")
                except Exception:
                    pass  

        await asyncio.sleep(10)

@dp.message(Command('start'))
async def start(message:Message):
    await message.answer("Привет!\n"
                         "Я могу помочь с рассылкой! \n\n"
                         "Команды: \n"
                         "/subscribe - подписаться на уведомления! \n"
                         "/unsubscribe - отписаться! \n"
                         "/subscribers - список подписчеков!")
    

@dp.message(Command("subscribe"))
async def subscribe(message:Message):
    user_id = message.from_user.id
    subscribers.add(user_id)

    
    await message.answer("Вы подписались")
    
@dp.message(Command("unsubscribe"))
async def unsubscribe(message:Message):
    user_id = message.from_user.id
    subscribers.discard(user_id)

    
    await message.answer("Вы отписались")

@dp.message(Command("subscribers"))
async def subscribers_cmd(message:Message):
    if not subscribers:
        await message.answer("Пока никого нет!")
        return
    
    text = "Подписчики:\n"
    for uid in subscribers:
        text += f"{uid}\n"
    await message.answer(text)

async def main():
    asyncio.create_task(notifier())  # запускаем фоновую задачу
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())