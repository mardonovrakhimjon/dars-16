puters = [1, 2, 3, 7, 8, 9]

result = []
i = 0
while i < len(puters):
    nat = i + 1
    while nat < len(puters):
        if puters[i] + puters[nat] == 10:
            result.append([puters[i], puters[nat]])

        nat += 1

    i += 1

print(result)