import google.generativeai as genai

genai.configure(api_key='AIzaSyAQCdeOuKwGebF7_ZKc-Z5Bh15xonCgscc')

print("Available models:")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f"{m.name}")
