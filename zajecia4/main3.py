liczby = []
n = int(input("Podaj ilosc liczb "))
suma = 0
for i in range(n):
    t = int(input())
    liczby.append(t)


for i in range(n):
    suma = suma + liczby[i]

srednia = suma / n

print(f"Suma: {suma}")
print(f"Srednia: {srednia}")