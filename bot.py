from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = "8383040784:AAEJzyIUG9Ku7T5fdEB19MzvPnPfqM0OQ-U"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привіт! Я працюю.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"Ти написав: {text}")

async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args  # список аргументів після команди
    if len(args) != 2:
        await update.message.reply_text("Використання: /add <число1> <число2>")
        return

    try:
        a = float(args[0])
        b = float(args[1])
    except ValueError:
        await update.message.reply_text("Потрібно вводити числа.")
        return

    result = a + b
    await update.message.reply_text(f"Результат: {result}")





def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    app.run_polling()
    app.add_handler(CommandHandler("add", add))


if __name__ == "__main__":
    main()

#
