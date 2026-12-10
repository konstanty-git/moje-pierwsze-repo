def sumuj(n, x):
    sum = 0
    for i in range(n):
        sum = sum + x[i]
    return sum

liczba = int(input())
b = []
tmp = 0
for i in range(liczba):
        tmp = int(input())
        b.append(tmp)

print(sumuj(liczba, b))