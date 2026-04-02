list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7]

inter = []
for num in list1:
    if num in list2:
        inter.append(num)
print(inter)