list1 = [1, 2, 3, 4]
list2 = [4, 5, 6, 7]

inter = 0
while inter < len(list1):
    temp = list1[inter]
    list1[inter] = list2[inter]
    list2[inter] = temp

    inter += 1

print(list1)
print(list2)