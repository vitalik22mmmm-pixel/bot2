import logging
import asyncio
import json
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, WebAppInfo
from aiogram.filters import CommandStart
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

# ─── НАСТРОЙКИ ────────────────────────────────────────────────────────────────
BOT_TOKEN   = "8642453264:AAG_CjAAOCXWkgOs-H4eivPtIdM9uMLc2Is"         # токен от @BotFather
ADMIN_ID    = 570734457                  # твой Telegram ID (от @userinfobot)
MINI_APP_URL = "https://illustrious-crumble-7fd61e.netlify.app/"  # URL где лежит index.html
# ──────────────────────────────────────────────────────────────────────────────

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp  = Dispatcher(storage=MemoryStorage())


@dp.message(CommandStart())
async def cmd_start(message: Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[[
            KeyboardButton(
                text="🤸 Записаться на тренировку",
                web_app=WebAppInfo(url=MINI_APP_URL)
            )
        ]],
        resize_keyboard=True
    )
    await message.answer(
        "Привет! 🌿\n\n"
        "Добро пожаловать в Stretching Studio.\n"
        "Нажми кнопку ниже, чтобы выбрать дату и время тренировки:",
        reply_markup=kb
    )


@dp.message(F.web_app_data)
async def handle_webapp_data(message: Message):
    try:
        data = json.loads(message.web_app_data.data)
    except Exception:
        await message.answer("Ошибка при получении данных. Попробуй ещё раз.")
        return

    type_label  = data.get("typeLabel", "—")
    date_label  = data.get("date", "—")
    time_label  = data.get("time", "—")
    user        = message.from_user
    username    = f"@{user.username}" if user.username else f"id:{user.id}"
    full_name   = user.full_name or "Неизвестно"

    # Подтверждение клиенту
    await message.answer(
        f"✅ Запись подтверждена!\n\n"
        f"📋 {type_label}\n"
        f"📅 {date_label}\n"
        f"🕐 {time_label}\n\n"
        f"Ждём вас! Если нужно что-то изменить — напишите нам. 🤸"
    )

    # Уведомление админу
    await bot.send_message(
        ADMIN_ID,
        f"🔔 Новая запись!\n\n"
        f"👤 Клиент:  {full_name} ({username})\n"
        f"🏷 Тип:     {type_label}\n"
        f"📅 Дата:    {date_label}\n"
        f"🕐 Время:   {time_label}"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
