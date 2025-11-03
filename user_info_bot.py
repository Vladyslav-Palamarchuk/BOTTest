

from telebot import TeleBot, types


bot = TeleBot("8383040784:AAEJzyIUG9Ku7T5fdEB19MzvPnPfqM0OQ-U")

users = {}

@bot.message_handler(commands=['go'])
def start(message):
    bot.send_message(message.chat.id, "Введи своє ім’я.")
    bot.register_next_step_handler(message, get_name)


def get_name(message):
    user_id = message.chat.id
    users[user_id] = {'name': message.text}
    bot.send_message(user_id, "Введи свій вік.")
    bot.register_next_step_handler(message, get_age)


def get_age(message):
    user_id = message.chat.id
    if not message.text.isdigit():
        bot.send_message(user_id, "Це не число. Введи вік ще раз.")
        bot.register_next_step_handler(message, get_age)
        return

    users[user_id]['age'] = int(message.text)
    name = users[user_id]['name']
    age = users[user_id]['age']
    bot.send_message(user_id, f"Добре. Тебе звати {name}, тобі {age}.")


bot.polling()