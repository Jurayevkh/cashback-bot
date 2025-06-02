
translations = {
    "uz": {
        "start": "Salom! Botga xush kelibsiz.",
        "choose_language": "Iltimos, tilni tanlang:",
        "language_set": "Til o'zbek tiliga o'zgartirildi.",
    },
    "en": {
        "start": "Hello! Welcome to the bot.",
        "choose_language": "Please choose your language:",
        "language_set": "Language has been set to English.",
    },
    "ru":{
        "start": "Здравствуйте! Добро пожаловать в бот.",
        "choose_language": "Пожалуйста, выберите язык:",
        "language_set": "Язык изменился на русский.",
    }
}

def get_translation(key:str, lang:str):
    return translations.get(lang, translations['en']).get(key, key)
    ...