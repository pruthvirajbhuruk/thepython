from telegram import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler

TOKEN = "8104805625:AAFhCIUa1fOjrfuhuY7eByXiXEHmVdsMCzc"

async def start(update, context):
    keyboard = [
        [
            InlineKeyboardButton(
                "Open Mini App",
                web_app=WebAppInfo(url="https://frontend-seven-theta-85.vercel.app/")
            )
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Click below to open the mini app 👇", reply_markup=reply_markup)

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()
