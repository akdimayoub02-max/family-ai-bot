import os
from telegram import (
    Update, InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application, CommandHandler,
    CallbackQueryHandler, ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

PRODUCTS = {
    "icloud": ("☁️ iCloud", "خدمات iCloud"),
    "chatgpt": ("🤖 ChatGPT", "خدمات الذكاء الاصطناعي"),
    "canva": ("🎨 Canva", "أدوات التصميم")
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("☁️ iCloud", callback_data="icloud")],
        [InlineKeyboardButton("🤖 ChatGPT", callback_data="chatgpt")],
        [InlineKeyboardButton("🎨 Canva", callback_data="canva")]
    ]
    await update.message.reply_text(
        "🔥 مرحبا بك في Family AI Store\n\nاختار القسم:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def choose(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    name, description = PRODUCTS[query.data]

    await query.edit_message_text(
        f"{name}\n\n{description}\n\n"
        "للاستفسار على المنتجات، تواصل مع الإدارة."
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(choose))
    app.run_polling()

if __name__ == "__main__":
    main()
