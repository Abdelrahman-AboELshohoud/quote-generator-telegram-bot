import os, logging
from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler, CallbackQueryHandler
from handlers.commands import start, quote, save, myquotes, language
from handlers.callbacks import callback_handler
from core import init_db

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

async def post_init(app):
    await app.bot.set_my_commands([
        ("start", "تشغيل البوت / Start"),
        ("quote", "اقتباس فوري / Get a quote"),
        ("save", "حفظ الاقتباس / Save last quote"),
        ("myquotes", "اقتباساتي المحفوظة / My saved quotes"),
        ("language", "تغيير اللغة / Switch language")
    ])

if __name__ == "__main__":
    init_db()
    app = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    for h in [("start", start), ("quote", quote), ("save", save),
              ("myquotes", myquotes), ("language", language)]:
        app.add_handler(CommandHandler(*h))
    app.add_handler(CallbackQueryHandler(callback_handler))
    logging.info("Bot ready 🚀")
    app.run_polling()