from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from core import _, get_db, send_quote

def list_keyboard(rows):
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(text=q["quote"][:35] + "…", callback_data=f"show_{q['id']}"),
            InlineKeyboardButton("❌", callback_data=f"del_{q['id']}")
        ] for q in rows
    ])

async def callback_handler(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    user = update.effective_user.id

    if data == "quote":
        await send_quote(query.message.chat_id, ctx)
    elif data == "save":
        last = ctx.user_data.get("last")
        if not last:
            await query.edit_message_text(_(user, "no_last"))
            return
        with get_db() as conn:
            conn.execute("INSERT INTO saves(user_id, quote, image) VALUES(?,?,?)",
                         (user, last["quote"], last["img"]))
        await query.edit_message_text(_(user, "saved"))
    elif data == "myquotes":
        with get_db() as conn:
            rows = conn.execute("SELECT id, quote FROM saves WHERE user_id=? ORDER BY id DESC", (user,)).fetchall()
        if not rows:
            await query.edit_message_text(_(user, "empty"))
            return
        kb = list_keyboard(rows)
        await query.edit_message_text(_(user, "choose"), reply_markup=kb)
    elif data == "lang":
        keyboard = [
            [InlineKeyboardButton("🇸🇦 عربي", callback_data="lang_ar"),
             InlineKeyboardButton("🇺🇸 English", callback_data="lang_en")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🌍 اختر اللغة / Choose Language:",
            reply_markup=reply_markup
        )
    elif data.startswith("lang_"):
        from core.i18n import LANG
        lang_code = data[5:]  
        LANG[user] = lang_code
        lang_name = "العربية" if lang_code == "ar" else "English"
        await query.edit_message_text(_(user, "set_lang").format(lang_name))
    elif data.startswith("show_"):
        quote_id = int(data[5:])
        with get_db() as conn:
            row = conn.execute("SELECT quote, image FROM saves WHERE id=? AND user_id=?", (quote_id, user)).fetchone()
            if row:
                await ctx.bot.send_photo(query.message.chat_id, photo=row["image"], caption=row["quote"])
            else:
                await query.edit_message_text("❌ Quote not found")
    elif data.startswith("del_"):
        quote_id = int(data[4:])
        with get_db() as conn:
            row = conn.execute("SELECT quote FROM saves WHERE id=? AND user_id=?", (quote_id, user)).fetchone()
            if row:
                conn.execute("DELETE FROM saves WHERE id=? AND user_id=?", (quote_id, user))
                short = row["quote"][:50] + "…" if len(row["quote"]) > 50 else row["quote"]
                await query.edit_message_text(_(user, "removed") + f"\n{short}")
            else:
                await query.edit_message_text("❌ Quote not found")