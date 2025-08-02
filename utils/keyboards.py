from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def menu_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📜 اقتباس جديد / New Quote", callback_data="quote")],
        [InlineKeyboardButton("💾 حفظ / Save", callback_data="save"),
         InlineKeyboardButton("📂 اقتباساتي / My Quotes", callback_data="myquotes")],
        [InlineKeyboardButton("⚙️ اللغة / Language", callback_data="lang")]
    ])