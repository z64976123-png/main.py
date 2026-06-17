main.pyfrom telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "You can use this token to access HTTP API:
7998662216:AAHRSdi67_rGL2M3Yc04DWZp2pNpFOKCgro

For a description of the Bot API, see this page: https://core.telegram.org/bots/api"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! به ربات انیمه خوش اومدی 🎌")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.run_polling()
