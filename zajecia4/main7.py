liczby = []
n = int(input("Podaj ilosc liczb "))
suma = 0 
zal = []

for i in range(n):
    t = int(input())
    liczby.append(t)

find = int(input())

for i in range(n):
    
    if liczby[i]==find:
        zal.append(i)

print(zal)