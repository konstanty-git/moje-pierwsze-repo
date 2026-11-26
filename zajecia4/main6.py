liczby = []
n = int(input("Podaj ilosc liczb "))
suma = 0 
zal = []

for i in range(n):
    t = int(input())
    while t>100 or t<0:
        t = int(input())
    liczby.append(t)

for i in range(n):
    suma = suma + liczby[i]
    if liczby[i]>49:
        zal.append(liczby[i])

srednia = suma / n

print(srednia)
print(zal)