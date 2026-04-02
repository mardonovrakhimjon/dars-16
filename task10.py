sozlar = ["kitob", "dastur", "AI", "hello", "python"]

eng_uzun = sozlar[0]

for soz in sozlar:
    if len(soz) > len(eng_uzun):
        eng_uzun = soz

print(eng_uzun)