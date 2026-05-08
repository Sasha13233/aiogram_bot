import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.types import FSInputFile
import os


# class Form(StatesGroup):
#     name = State()
#     age = State()
#     email = State()

TOKEN = "8761606928:AAGnIYp_hdVOBHmqYCMWBRS49W-Uug8mQ5U"

bot = Bot(token=TOKEN)
dp = Dispatcher()





async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
# @dp.message(Command("start"))
# async def start(message: Message, state: FSMContext):
#     await message.answer("Введите имя:",reply_markup=get_main_reply_keyboard())
#     await state.set_state(Form.name)




# @dp.message(Form.name, F.text)
# async def process_name(message: Message, state: FSMContext):
#     await state.update_data(name=message.text)
#     await message.answer("Введите возраст:")
#     await state.set_state(Form.age)



# @dp.message(Form.age, F.text)
# async def process_age(message: Message, state: FSMContext):
#     if not message.text.isdigit():
#         await message.answer("Возраст цифрами!")
#         return

#     age = int(message.text)
#     if age < 1 or age > 100:
#         await message.answer("От 1 до 100!")
#         return

#     await state.update_data(age=age)
#     await message.answer("Отлично!\n Теперь введите свою почту:")
#     await state.set_state(Form.email)

# @dp.message(Form.email, F.text)
# async def process_email(message: Message, state: FSMContext):
#     email = message.text

#     if "@" not in email or "." not in email:
#         await message.answer("Некорректный email")
#         return

#     await state.update_data(email=email)
#     data = await state.get_data()

#     await message.answer(
#         f"Готово!\nИмя: {data['name']}\n Возраст: {data['age']}\nEmail: {data['email']}"
#     )

#     await state.clear()

# @dp.message(Command("cancel"))
# @dp.message(F.text.lower().in_(["cancel", "отмена"]))
# async def cancel(message: Message, state: FSMContext):
#     await state.clear()
#     await message.answer("Отменено")

# def get_main_reply_keyboard():
#     keyboard = ReplyKeyboardMarkup(
#         keyboard=[
#             [KeyboardButton(text="/cancel")]
            
#         ],
#         resize_keyboard=True
#     )

#     return keyboard


# @dp.message(F.photo)
# async def proccess_photo(message: Message):
#     photo = message.photo[-1]
#     file_id = photo.file_id

#     await message.answer(
#         f"Вы отправли фото!\nID photo: <code>{file_id}</code>",
#         parse_mode='HTML'
#     )

#     await message.answer_photo(file_id, caption="Вот ваше фото!!")


# @dp.message(F.video)
# async def proccess_video(message: Message):
#     video = message.video
#     file_id = video.file_id
#     duration = video.duration

#     await message.answer(
#         f"Вы отправли видео!\nID video: <code>{file_id}</code>\nДлительность:<code>{duration}</code>",
#         parse_mode='HTML'
#     )

#     await message.answer_video(file_id, caption="Вот ваше видео!!")



# @dp.message(F.animation)
# async def proccess_animation(message: Message):
#     animation = message.animation


#     await message.answer(
#         f"Вы отправли анимацию!\nID animation: <code>{animation.file_id}</code>",
#         parse_mode='HTML'
#     )

#     await message.answer_animation(animation.file_id, caption="Вот ваше анимация!!")



# @dp.message(F.document)
# async def proccess_document(message: Message, bot: Bot):
#     document = message.document
#     file_id = document.file_id
    
#     file = await bot.get_file(file_id)
#     file_path = file.file_path

#     local_path = f'downloads/{document.file_name}'

#     await bot.download_file(file_path, destination=local_path)

#     await message.answer('Файл сохранен!')



# @dp.message(Command("file"))
# async def send_file(message: Message):
#     try:
#         file = FSInputFile(r"files/example.txt")
#         await message.answer_document(file)
#     except Exception as e:
#         print("ОШИБКА:", e)
#         await message.answer(str(e))
#         path = "files/example.txt"




# def get_main_inline_keyboard():
#     keyboard = InlineKeyboardMarkup(
#         inline_keyboard=[
#             [
#                 InlineKeyboardButton(text="cтарт", callback_data="start"),
#                 InlineKeyboardButton(text="О боте", callback_data="about")
#             ],
#             [
#                 InlineKeyboardButton(text="Помощь", callback_data="help")
#             ]
#         ]
#     )
#     return keyboard


# @dp.callback_query(lambda c: c.data == "help")
# async def pricces_more_help(callback: CallbackQuery):
#     await callback.message.a("Чем могу помочь?")




# @dp.message(CommandStart())
# @dp.message(F.text.lower() == "старт")
# async def start(message: Message):
#     await message.answer("*Привет*", parse_mode="Markdown",reply_markup=get_main_reply_kayboard())

# @dp.message(Command("help"))
# async def help(message:Message):
#     await message.answer("Чем могу помочь?",reply_markup=get_main_inline_keyboard())

# # __ - курсив
# # perse_mode="HTML"

# async def main():
#     print("Запуск polling...")
#     try:
#         await dp.start_polling(bot)
#     finally:
#         await bot.session.close()

# if __name__ == '__main__':
#     asyncio.run(main())