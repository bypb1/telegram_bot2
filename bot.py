import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters import Command

API_TOKEN = "8294511787:AAEgFQUNXjMG4Ar972N4ZE1QAcvIAFX1seI"
logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# ==== Главное меню ====
def main_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📚 Список курсов", callback_data="menu_courses")],
            [InlineKeyboardButton(text="🔔 Наш ТГ канал", url="https://t.me/bypb_1")],
            [InlineKeyboardButton(text="❓ Помощь", callback_data="menu_help")]
        ]
    )
    return kb

# ==== Меню курсов (выбор курса) ====
def courses_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="1️⃣ Как похудеть без изнурительных диет", callback_data="course_1")],
            [InlineKeyboardButton(text="2️⃣ Как набрать мышечную массу", callback_data="course_2")],
            [InlineKeyboardButton(text="3️⃣ Правильное питание без срывов", callback_data="course_3")],
            [InlineKeyboardButton(text="⬅️ Назад", callback_data="menu_back")]
        ]
    )
    return kb

# ==== Кнопка купить для курса ====
def buy_button(course_url: str) -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💳 Купить курс", url=course_url)],
            [InlineKeyboardButton(text="⬅️ Назад к списку курсов", callback_data="menu_courses")]
        ]
    )
    return kb

# ==== Описание курсов ====
course_descriptions = {
    "course_1": "📖 *Как похудеть без изнурительных диет*\n\nВ этом курсе вы узнаете, как безопасно и эффективно сбросить вес без строгих ограничений, с пошаговым планом питания и тренировок.",
    "course_2": "📖 *Как набрать мышечную массу*\n\nВсе о тренировках, правильном питании и восстановлении для эффективного набора мышц, без перетренированности.",
    "course_3": "📖 *Правильное питание без срывов*\n\nНаучитесь строить рацион, который работает, избегая срывов и стрессов, с практическими советами и планами питания."
}

course_urls = {
    "course_1": "https://buy.stripe.com/test_3cI5kC9wo7yqaXs8BdfYY02",
    "course_2": "https://buy.stripe.com/test_8x27sK4c47yq7Lg9FhfYY01",
    "course_3": "https://buy.stripe.com/test_fZu9AS23W3iad5A2cPfYY00"
}

# ==== Команды ====
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! 👋 Добро пожаловать в бот курсов.",
        reply_markup=main_menu()
    )

# ==== Обработка кнопок ====
@dp.callback_query()
async def handle_callback(call: types.CallbackQuery):
    if call.data == "menu_courses":
        await call.message.edit_text(
            "Выберите курс для просмотра:",
            reply_markup=courses_menu()
        )
    elif call.data in course_descriptions:
        desc = course_descriptions[call.data]
        url = course_urls[call.data]
        await call.message.edit_text(
            desc,
            reply_markup=buy_button(url),
            parse_mode="Markdown"
        )
    elif call.data == "menu_help":
        await call.message.edit_text(
            "Если есть вопросы, пишите сюда: @АККАУНТ_ПОДДЕРЖКИ",
            reply_markup=main_menu()
        )
    elif call.data == "menu_back":
        await call.message.edit_text(
            "Главное меню:",
            reply_markup=main_menu()
        )
    await call.answer()  # убирает «часики» на кнопке

# ==== Запуск бота ====
if __name__ == "__main__":
    import asyncio
    async def main():
        await dp.start_polling(bot)

    asyncio.run(main())
