

import os
import logging
import asyncio
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

users = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    users.add(user.id)

    await update.message.reply_text(
        "🇺🇦 KR MONITORING\n\n"
        "Бот запущен!\n\n"
        "Доступные команды:\n"
        "/start - запуск\n"
        "/help - помощь\n"
        "/stats - статистика"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "KR MONITORING\n\n"
        "Здесь будут гражданские уведомления "
        "из подключённых публичных источников."
    )

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"👥 Пользователей в текущей сессии: {len(users)}"
    )

async def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN не задан!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("stats", stats))

    print("KR MONITORING запущен!")

    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
  
