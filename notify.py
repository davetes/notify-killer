from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
#this is for try
# CONFIGURATION
YOUR_TELEGRAM_ID = 911608626
TARGET_USERNAME = "Hope122324"
BOT_TOKEN = "8421703247:AAExC7Hhttp5VY4B4-FPqWhVcd9ZPGzHaHU"

async def monitor_group(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    if not message:
        return

    sender = message.from_user
    if sender.username and sender.username.lower() == TARGET_USERNAME.lower():
        alert_msg = f"📢 Message from @{TARGET_USERNAME} in group '{message.chat.title}':\n\n{message.text}"
        await context.bot.send_message(chat_id=YOUR_TELEGRAM_ID, text=alert_msg)

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, monitor_group))
    print("🤖 Bot is running...")
    app.run_polling()  # run_polling is a blocking call that handles the async loop internally
