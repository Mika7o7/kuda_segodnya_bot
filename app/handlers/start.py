from telegram import ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import ConversationHandler
from app.config import STATES, GOAL_OPTIONS

async def start(update, context):
    reply_keyboard = [[KeyboardButton(option)] for option in GOAL_OPTIONS]
    await update.message.reply_text(
        "Привет 👋\nЯ помогу тебе выбрать, куда сегодня сходить — поесть, потусить или просто расслабиться.\n"
        "Ответь на несколько вопросов, и я подберу идеальные места под твое настроение 😎",
        reply_markup=ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=True, resize_keyboard=True)
    )
    return STATES['GOAL']