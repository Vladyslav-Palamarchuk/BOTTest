from telebot import TeleBot, types

bot = TeleBot("8383040784:AAEJzyIUG9Ku7T5fdEB19MzvPnPfqM0OQ-U")  # встав свій токен з BotFather

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привіт! Я працюю. Напиши /menu щоб побачити кнопки.")

@bot.message_handler(commands=['menu'])
def menu(message):
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton("Привіт 👋", callback_data='hello')
    btn2 = types.InlineKeyboardButton("Про мене 💬", callback_data='about')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, "Оберіть опцію:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == 'hello':
        bot.send_message(call.message.chat.id, "Вітаю тебе!")
    elif call.data == 'about':
        bot.send_message(call.message.chat.id, "Я тестовий бот, написаний на Python.")

bot.polling()
#
