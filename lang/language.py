# lang/language.py

try:
    from googletrans import Translator
    translator = Translator()
    TRANSLATION_ENABLED = True
except:
    TRANSLATION_ENABLED = False

def to_english(text, lang):
    if not TRANSLATION_ENABLED or lang == "en":
        return text
    try:
        return translator.translate(text, dest="en").text
    except:
        return text

def from_english(text, lang):
    if not TRANSLATION_ENABLED or lang == "en":
        return text
    try:
        return translator.translate(text, dest=lang).text
    except:
        return text
