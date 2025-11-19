from deep_translator import GoogleTranslator


text = input("Enter your text:")
dest_lang = input("choose your target language (e.g. en,fr,or de):")

translated = GoogleTranslator(source="auto" , target=dest_lang).translate(text)

print("Your text:" , text)
print("Translated text:" , translated)
