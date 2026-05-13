import pandas as pd

rows = [
    # English reasoning
    ("english_reasoning", "Why do seasons change on Earth?"),
    ("english_reasoning", "Explain gravity simply."),
    ("english_reasoning", "Why do humans sleep?"),
    ("english_reasoning", "How does the internet work?"),
    ("english_reasoning", "What would happen without gravity?"),
    ("english_reasoning", "Why is water important for life?"),
    ("english_reasoning", "Explain photosynthesis in simple terms."),
    ("english_reasoning", "Why are vaccines important?"),
    ("english_reasoning", "What is the difference between weather and climate?"),
    ("english_reasoning", "Why do countries have laws?"),

    # Hindi
    ("hindi", "भारत की राजधानी क्या है?"),
    ("hindi", "पानी जीवन के लिए क्यों आवश्यक है?"),
    ("hindi", "महात्मा गांधी कौन थे?"),
    ("hindi", "कंप्यूटर क्या है?"),
    ("hindi", "इंटरनेट क्या है?"),
    ("hindi", "सूर्य मंडल क्या है?"),
    ("hindi", "पेड़ पर्यावरण के लिए क्यों महत्वपूर्ण हैं?"),
    ("hindi", "भारत में मानसून क्यों महत्वपूर्ण है?"),
    ("hindi", "टीका क्यों जरूरी है?"),
    ("hindi", "समय पर सोना क्यों अच्छा है?"),

    # Tamil
    ("tamil", "இந்தியாவின் தலைநகர் என்ன?"),
    ("tamil", "தண்ணீர் ஏன் முக்கியம்?"),
    ("tamil", "கணினி என்றால் என்ன?"),
    ("tamil", "இணையம் எப்படி வேலை செய்கிறது?"),
    ("tamil", "மனிதர்கள் ஏன் தூங்க வேண்டும்?"),
    ("tamil", "சூரிய குடும்பம் என்றால் என்ன?"),
    ("tamil", "மரங்கள் ஏன் முக்கியம்?"),
    ("tamil", "தடுப்பூசிகள் ஏன் முக்கியம்?"),
    ("tamil", "மழைக்காலம் ஏன் முக்கியம்?"),
    ("tamil", "வானிலை மற்றும் காலநிலை என்ன வித்தியாசம்?"),

    # Malayalam
    ("malayalam", "കേരളത്തിന്റെ തലസ്ഥാനം ഏതാണ്?"),
    ("malayalam", "വെള്ളം എന്തുകൊണ്ട് പ്രധാനമാണ്?"),
    ("malayalam", "കമ്പ്യൂട്ടർ എന്താണ്?"),
    ("malayalam", "ഇന്റർനെറ്റ് എങ്ങനെ പ്രവർത്തിക്കുന്നു?"),
    ("malayalam", "മനുഷ്യർ എന്തുകൊണ്ട് ഉറങ്ങണം?"),
    ("malayalam", "സൗരയൂഥം എന്താണ്?"),
    ("malayalam", "മരങ്ങൾ എന്തുകൊണ്ട് പ്രധാനമാണ്?"),
    ("malayalam", "വാക്സിനുകൾ എന്തുകൊണ്ട് ആവശ്യമാണ്?"),
    ("malayalam", "മഴക്കാലം എന്തുകൊണ്ട് പ്രധാനമാണ്?"),
    ("malayalam", "കാലാവസ്ഥയും കാലാവസ്ഥാമാറ്റവും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?"),

    # Code-switching
    ("codeswitch", "Explain gravity in Hinglish."),
    ("codeswitch", "Tamil and English mix करके photosynthesis explain करो."),
    ("codeswitch", "AI kya hota hai? Explain in simple Hinglish."),
    ("codeswitch", "Internet எப்படி work செய்கிறது? Explain in Tanglish."),
    ("codeswitch", "Vaccines எப்படி work பண்ணுகிறது?"),
    ("codeswitch", "Exercise kyu important hai? Hindi and English mix."),
    ("codeswitch", "Why should students sleep properly? Hindi and English mix."),
    ("codeswitch", "Monsoon India ke liye क्यों important hai?"),
    ("codeswitch", "Computer endhaanu? Explain in Malayalam-English mix."),
    ("codeswitch", "Climate change kya hai? Simple mix language mein batao."),

    # Math
    ("math", "What is 25 multiplied by 16?"),
    ("math", "What is 18 percent of 250?"),
    ("math", "Solve x + 5 = 12."),
    ("math", "What is 9 squared?"),
    ("math", "Convert 0.75 to percentage."),
    ("math", "If a car travels 120 km in 2 hours, what is its average speed?"),
    ("math", "What is 144 divided by 12?"),
    ("math", "If a shopkeeper sells 3 pens for 15 rupees, how much do 10 pens cost?"),
    ("math", "A triangle has angles 60, 60, and 60. What type of triangle is it?"),
    ("math", "What is 15 times 7 plus 10?")
]

df = pd.DataFrame(rows, columns=["category", "prompt"])
df.to_csv("prompts_v2.csv", index=False, encoding="utf-8")
print("Created prompts_v2.csv with", len(df), "rows")