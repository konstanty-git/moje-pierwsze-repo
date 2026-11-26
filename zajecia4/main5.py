liczby = []
n = int(input("Podaj ilosc liczb "))


for i in range(n):
    t = int(input())
    liczby.append(t)

naj = liczby[0]

for i in range(n):
    if liczby[i]>naj:
        naj = liczby[i]

print(f"najmniejsza {naj}")