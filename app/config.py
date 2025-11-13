import os
from dotenv import load_dotenv

load_dotenv()



TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
DATABASE_URL = os.getenv("DATABASE_URL")
REDIS_URL = os.getenv("REDIS_URL")
YANDEX_API_KEY = os.getenv('YANDEX_API_KEY')

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "logs/bot.log")

# Константы для FSM состояний
STATES = {
    'GOAL': 1,
    'BUDGET': 2,
    'CUISINE': 3,
    'MOOD': 4,
    'LOCATION': 5,
}

# Опции для вопросов (из твоего описания)
GOAL_OPTIONS = ['🍸 Выпить и потусить', '🍽️ Вкусно поесть', '💃 Танцы и музыка', '☕️ Спокойный вечер', '❤️ Романтическое место', '🎭 Что-то необычное']
BUDGET_OPTIONS = ['💸 До 1000 ₽', '💵 1000–3000 ₽', '💳 3000–6000 ₽', '💎 Без ограничений']
CUISINE_OPTIONS = ['🇷🇺 Русская', '🇮🇹 Итальянская', '🇬🇪 Грузинская', '🇯🇵 Японская', '🌮 Мексиканская', '🥗 Не важно']
MOOD_OPTIONS = ['🔥 Шумно и весело', '😌 Уютно и спокойно', '🎶 Музыка и танцы', '🌆 Красивый вид', '😎 Хочу познакомиться с кем-нибудь']
LOCATION_OPTIONS = ['ЦАО', 'Тверская', 'Патрики', 'Москва-Сити', 'Не важно']