# app/main.py
import asyncio
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ConversationHandler,
    ContextTypes,
)
from telegram.error import TimedOut, NetworkError

from app.handlers.start import start
from app.handlers.questions import (
    goal_handler,
    budget_handler,
    cuisine_handler,
    mood_handler,
    location_handler,
)
from app.config import TELEGRAM_TOKEN, STATES
from app.services.db import init_db
from app.services.logger import logger
from app.data.seed import seed_venues


async def prepare_bot() -> None:
    """Инициализация БД и данных перед запуском бота."""
    logger.info("Инициализация базы данных и сидирование...")
    await init_db()
    await seed_venues()
    logger.info("Подготовка завершена")


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Глобальный обработчик ошибок — чтобы бот не умирал молча."""
    logger.error("Произошла ошибка при обработке обновления:", exc_info=context.error)

    if isinstance(context.error, (TimedOut, NetworkError)):
        logger.warning("Сетевая ошибка (таймаут или потеря соединения). Продолжаем работать...")


def main() -> None:
    # Сначала инициализируем БД
    asyncio.run(prepare_bot())

    # Создаём приложение с увеличенными таймаутами (это главное спасение от TimedOut в РФ)
    app = (
        Application.builder()
        .token(TELEGRAM_TOKEN)
        .read_timeout(40)          # критично
        .connect_timeout(40)       # критично
        .pool_timeout(60)
        .connection_pool_size(100)
        .build()
    )

    # Добавляем обработчик ошибок
    app.add_error_handler(error_handler)

    # ConversationHandler
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            STATES["GOAL"]: [MessageHandler(filters.TEXT & ~filters.COMMAND, goal_handler)],
            STATES["BUDGET"]: [MessageHandler(filters.TEXT & ~filters.COMMAND, budget_handler)],
            STATES["CUISINE"]: [MessageHandler(filters.TEXT & ~filters.COMMAND, cuisine_handler)],
            STATES["MOOD"]: [MessageHandler(filters.TEXT & ~filters.COMMAND, mood_handler)],
            STATES["LOCATION"]: [MessageHandler(filters.TEXT & ~filters.COMMAND, location_handler)],
        },
        fallbacks=[],
        per_message=False,   # стабильнее
        allow_reentry=True,  # можно перезапустить /start не завершая разговор
    )

    app.add_handler(conv_handler)

    logger.info("Бот запущен. Ожидаю сообщения...")

    # Запускаем polling с хорошими таймаутами
    app.run_polling(
        drop_pending_updates=True,   # чистим очередь при рестарте
        allowed_updates=None,        # принимаем всё
    )


if __name__ == "__main__":
    main()