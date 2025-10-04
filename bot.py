import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import openai

TELEGRAM_TOKEN = '7585725591:AAFC8UNpUQ8s19WjOw3NthXmzB-o6D7E-IQ'
OPENAI_API_KEY = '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'

openai.api_key = OPENAI_API_KEY

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": user_text}]
    )
    reply = response.choices[0].message.content
    await update.message.reply_text(reply)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    app.run_polling()