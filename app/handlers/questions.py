from telegram import ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import ConversationHandler
from app.config import STATES, BUDGET_OPTIONS, CUISINE_OPTIONS, MOOD_OPTIONS, LOCATION_OPTIONS
from app.handlers.utils import get_reply_keyboard

# Хардкод-заведения для MVP (потом из DB/API)
VENUES = [
    {'name': 'Bar City Lights', 'check': '2500 ₽', 'atmosphere': 'DJ, коктейли, панорамный вид', 'location': 'Москва-Сити'},
    {'name': 'Strelka Bar', 'check': '2000–3000 ₽', 'atmosphere': 'Фешенебельно, вид на Храм', 'location': 'Берсеневская наб.'},
    # Добавь больше...
]

async def goal_handler(update, context):
    context.user_data['goal'] = update.message.text
    await update.message.reply_text("Сколько готов потратить на человека?", reply_markup=get_reply_keyboard(BUDGET_OPTIONS))
    return STATES['BUDGET']

async def budget_handler(update, context):
    context.user_data['budget'] = update.message.text
    await update.message.reply_text("Что хочешь поесть/попробовать?", reply_markup=get_reply_keyboard(CUISINE_OPTIONS))
    return STATES['CUISINE']

async def cuisine_handler(update, context):
    context.user_data['cuisine'] = update.message.text
    await update.message.reply_text("Какое настроение у тебя сегодня?", reply_markup=get_reply_keyboard(MOOD_OPTIONS))
    return STATES['MOOD']

async def mood_handler(update, context):
    context.user_data['mood'] = update.message.text
    await update.message.reply_text("Где ты сейчас или где хочешь гулять?", reply_markup=get_reply_keyboard(LOCATION_OPTIONS))
    return STATES['LOCATION']

async def location_handler(update, context):
    context.user_data['location'] = update.message.text
    # Здесь вызов рекомендаций
    await recommend(update, context)
    return ConversationHandler.END

async def recommend(update, context):
    # Простая логика: фильтр по user_data (потом улучшим с DB/API)
    selected_venues = VENUES[:3]  # Фильтруй по критериям
    text = "🎯 По твоим ответам — вот, куда стоит сходить:\n\n"
    for venue in selected_venues:
        text += f"🍹 {venue['name']}\n💰 Средний чек: {venue['check']}\n🎵 Атмосфера: {venue['atmosphere']}\n📍 {venue['location']}\n\n"
    await update.message.reply_text(text)