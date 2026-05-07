import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from groq import Groq

groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    
    response = groq_client.chat.completions.create(
        messages=[{"role": "user", "content": user_text}],
        model="llama-3.3-70b-versatile",
    )
    
    answer = response.choices[0].message.content
    await update.message.reply_text(answer)

app = ApplicationBuilder().token(os.environ.get("BOT_TOKEN")).build()
app.add_handler(MessageHandler(filters.TEXT, handle_message))
app.run_polling()