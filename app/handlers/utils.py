from telegram import ReplyKeyboardMarkup, KeyboardButton

def get_reply_keyboard(options):
    return ReplyKeyboardMarkup([[KeyboardButton(opt)] for opt in options], one_time_keyboard=True, resize_keyboard=True)