from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Masukkan Token Anda
TOKEN = "8457311020:AAE5DJFi7HmqIS03EWuyZ2_GAmG7ddz0Z8k"

# Command /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo! Bot Telegram Anda sudah aktif 🚀")

# Command /info
async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Ini adalah bot untuk informasi cryptocurrency.")

# Main Program
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("info", info))

    print("Bot berjalan... Tekan Ctrl+C untuk berhenti")
    app.run_polling()

if __name__ == "__main__":
    main()
