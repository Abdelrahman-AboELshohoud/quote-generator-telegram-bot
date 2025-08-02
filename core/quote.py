import os
import random
import requests
from .i18n import LANG

AR_QUOTES = [
    "لا تيأس، فالصبر مفتاح الفرج.",
    "ابدأ دائمًا بالخطوة الصغيرة، فالعظماء بدأوا مثلك.",
    "ما تفعله اليوم يصنع غدك.",
    "كن قوياً، فالرياح لا تهزم الجبال.",
    "النجاح الحقيقي هو أن تكون نفسك في عالم يريدك أن تكون غيرك."
]

EN_QUOTES = [
    "Don’t watch the clock; do what it does—keep going.",
    "Dream big and dare to fail.",
    "What you do today can improve all your tomorrows.",
    "Strength grows in the moments you think you can’t go on.",
    "Success is liking yourself and what you do."
]

def pick_quote(user_id):
    return random.choice(AR_QUOTES if _lang(user_id) == "ar" else EN_QUOTES)

def _lang(uid):
    return LANG.get(uid, "ar")  

async def send_quote(chat_id, ctx):
    text = pick_quote(chat_id)
    url = "https://api.unsplash.com/photos/random?query=nature,positive&orientation=landscape"
    headers = {"Authorization": f"Client-ID {os.getenv('UNSPLASH_ACCESS_KEY')}"}
    img = requests.get(url, headers=headers, timeout=10).json()["urls"]["regular"]
    await ctx.bot.send_photo(chat_id, photo=img, caption=text)
    ctx.user_data["last"] = {"quote": text, "img": img}