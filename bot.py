from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text == "hi":
        await update.message.reply_text("Hello 👋")

    elif text == "price":
        await update.message.reply_text("Price starts from 999 BDT 💰")

    elif text == "product":
        await update.message.reply_text("shirt, t-shirt, pant")

    elif text == "help":
        await update.message.reply_text("Type: hi / price / help")

    else:
        await update.message.reply_text("I didn't understand 😅")

app = ApplicationBuilder().token("Your TOken here").build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

print("Bot is running...")
app.run_polling()