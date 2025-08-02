LANG = {}

def _(user_id, key):
    lang = LANG.get(user_id, "ar")
    translations = {
        "ar": {
            "start": "أهلاً! سأرسل لك اقتباسًا ملهمًا كل صباح. استخدم /quote لاختباره الآن.",
            "saved": "✅ تم الحفظ.",
            "no_last": "لا يوجد اقتباس لحفظه.",
            "empty": "لا توجد اقتباسات محفوظة.",
            "removed": "✅ تم الحذف.",
            "set_lang": "تم تغيير اللغة إلى {}.",
            "menu": "📋 اختر أحد الخيارات:",
            "choose": "اختر:"
        },
        "en": {
            "start": "Hi! I'll send you an inspiring quote every morning. Use /quote to try it now.",
            "saved": "✅ Saved.",
            "no_last": "Nothing to save.",
            "empty": "No saved quotes.",
            "removed": "✅ Removed.",
            "set_lang": "Language set to {}.",
            "menu": "📋 Choose an option:",
            "choose": "Choose:"
        }
    }
    
  
    try:
        return translations[lang][key]
    except KeyError:
        
        try:
            return translations["ar"][key]
        except KeyError:
            return translations["en"].get(key, f"Missing translation: {key}")