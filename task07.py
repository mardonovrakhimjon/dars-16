words = ["kitob", "dastur", "AI", "hello", "python"]

gr_1 = []
gr_2 = []
gr_3 = []


for word in words:
    if len(word) <= 3:
        gr_1.append(word)
    elif len(word) < 6:
        gr_2.append(word)
    else:
        gr_3.append(word)

    
print(gr_1)
print(gr_2)
print(gr_3)