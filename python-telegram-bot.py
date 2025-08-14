from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler

# === BOT SETTINGS ===
TOKEN = "8107847253:AAFmiicoHb0_nIFmRU01NVlpcDf_VbH1dxo"  # Replace with your bot token

# === START COMMAND ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🌐 Website", url="https://iptvamsterdam.nl/")],
        [InlineKeyboardButton("💬 WhatsApp", url="https://wa.me/+447402590783")],
        [InlineKeyboardButton("📄 Prices", url="https://iptvamsterdam.nl/prijzen/")],
        [InlineKeyboardButton("📺 Channel List", url="https://iptvamsterdam.nl/zenders/")],
        [InlineKeyboardButton("🎁 Free Trial", callback_data="free_trial")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    welcome_text = (
        "🎉 Welcome to IPTV Amsterdam! 🎉\n\n"
        "Enjoy **4K IPTV** with 10,000+ channels and VOD.\n"
        "Choose an option below:"
    )
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)

# === BUTTON HANDLER ===
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "free_trial":
        await query.edit_message_text(
            "🎁 To get your free IPTV test code, contact us here:\n\n"
            "💬 WhatsApp: https://wa.me/+447402590783\n"
            "📨 Telegram: https://t.me/SOFTWAREPRO"
        )

# === MESSAGE HANDLER ===
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❓ Please use the menu. Type /start to see options again."
    )

# === MAIN FUNCTION ===
def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 IPTV Amsterdam Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
