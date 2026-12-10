def wynik():
    w = int(input())
    while w<0 or w>100:
        print("niepoprawny wynik")
        w = int(input())
    
    return w

def srednia(nn, tab):
    suma = 0
    for i in range(nn):
        suma = suma + tab[i]
    return suma/n


def zaliczenia(x, t):
    zal = 0
    for i in range(x):
        if t[i]>49:
            zal = zal + 1
    return zal


n = int(input())
wyniki = []


for i in range(n):
    poprawny_wynik = wynik()
    wyniki.append(poprawny_wynik)

print(f"Wyniki: {wyniki}")
print(f"Srednia: {srednia(n,wyniki)}")
print(f"Ile zaliczen: {zaliczenia(n,wyniki)}")