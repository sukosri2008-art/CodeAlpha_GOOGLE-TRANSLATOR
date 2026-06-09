from deep_translator import GoogleTranslator as GT
source_language=input("Enter the language:")#the input language is given 
target_language=input("Enter the language:")#the output language is given 
text=input("The text to be translated is:")#the text to be translated is given 
translated=GT(source=source_language,target=target_language).translate(text)
print("Translated Text:",translated)
