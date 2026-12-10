def dodatnie(n, x):
    d = []
    for i in range(n):
        if x[i]> 0:
            d.append(x[i])
    return d

liczba = int(input())
b = []
tmp = 0
for i in range(liczba):
        tmp = int(input())
        b.append(tmp)
print(b)
print(dodatnie(liczba, b))