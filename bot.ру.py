import asyncio
import urllib.parse
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

API_TOKEN = "8899543293:AAEtLlRpWwINCFNseoQTZih-ko1hpVc2Yzs"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# База для хранения твоих запросов
user_requests = {}

# Команда /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("🤖 Привет! Я твой умный поисковый бот.\nНапиши мне любое слово или фразу, и я подготовлю удобные кнопки для поиска!")

# Ловим любой текст от тебя
@dp.message()
async def handle_text(message: types.Message):
    search_query = message.text
    user_requests[message.from_user.id] = search_query
    
    # Создаем интерактивные кнопки
    builder = InlineKeyboardBuilder()
    builder.add(types.InlineKeyboardButton(text="🔎 Найти на GitHub", callback_data="go_github"))
    builder.add(types.InlineKeyboardButton(text="🌐 Найти в Google", callback_data="go_google"))
    
    await message.answer(
        f"Получил запрос: '<b>{search_query}</b>'\nГде ищем?", 
        parse_mode="HTML", 
        reply_markup=builder.as_markup()
    )

# Обработка кнопки GitHub
@dp.callback_query(lambda c: c.data == "go_github")
async def process_github(callback_query: types.CallbackQuery):
    user_id = callback_query.from_user.id
    query = user_requests.get(user_id, "Python")
    
    encoded_query = urllib.parse.quote(query)
    github_url = f"https://github.com/search?q={encoded_query}&type=repositories"
    
    await bot.edit_message_text(
        chat_id=user_id, 
        message_id=callback_query.message.message_id, 
        text=f"🚀 Ссылка готова!\n\n👉 <a href='{github_url}'>Кликни сюда, чтобы открыть поиск по '{query}' на GitHub</a>",
        parse_mode="HTML"
    )
    await callback_query.answer()

# Обработка кнопки Google
@dp.callback_query(lambda c: c.data == "go_google")
async def process_google(callback_query: types.CallbackQuery):
    user_id = callback_query.from_user.id
    query = user_requests.get(user_id, "Python")
    
    encoded_query = urllib.parse.quote(query)
    google_url = f"https://www.google.com/search?q={encoded_query}"
    
    await bot.edit_message_text(
        chat_id=user_id, 
        message_id=callback_query.message.message_id, 
        text=f"🔥 Ссылка сформирована!\n\n👉 <a href='{google_url}'>Кликни сюда, чтобы открыть результаты в Google для '{query}'</a>",
        parse_mode="HTML"
    )
    await callback_query.answer()

# Главная функция запуска
async def main():
    print("Супер-бот на кнопках успешно запущен и ждет команд...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())