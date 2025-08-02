from telegram.ext import ContextTypes
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from core import send_quote, _, get_db

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(_(update.effective_user.id, "start"))

async def quote(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await send_quote(update.effective_chat.id, ctx)

async def save(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.id
    last = ctx.user_data.get("last")
    if not last:
        await update.message.reply_text(_(user, "no_last"))
        return
    with get_db() as conn:
        conn.execute("INSERT INTO saves(user_id, quote, image) VALUES(?,?,?)",
                     (user, last["quote"], last["img"]))
    await update.message.reply_text(_(user, "saved"))

async def myquotes(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    from handlers.callbacks import list_keyboard
    user = update.effective_user.id
    with get_db() as conn:
        rows = conn.execute("SELECT id, quote FROM saves WHERE user_id=? ORDER BY id DESC", (user,)).fetchall()
    if not rows:
        await update.message.reply_text(_(user, "empty"))
        return
    kb = list_keyboard(rows)
    await update.message.reply_text(_(user, "choose"), reply_markup=kb)

async def language(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
   
    if not ctx.args:
        keyboard = [
            [InlineKeyboardButton("🇸🇦 عربي", callback_data="lang_ar"),
             InlineKeyboardButton("🇺🇸 English", callback_data="lang_en")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(
            "🌍 اختر اللغة / Choose Language:",
            reply_markup=reply_markup
        )
        return
    

    if ctx.args[0] not in {"ar", "en"}:
        await update.message.reply_text("Usage: /language ar  or  /language en")
        return
    from core.i18n import LANG
    LANG[update.effective_user.id] = ctx.args[0]
    await update.message.reply_text(_(update.effective_user.id, "set_lang").format(ctx.args[0].upper()))

