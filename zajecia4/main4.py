liczby = []
n = int(input("Podaj ilosc liczb "))
dod = []

for i in range(n):
    t = int(input())
    liczby.append(t)


for i in range(n):
    if liczby[i] > 0:
        dod.append(liczby[i])

print(dod)
print(len(dod))