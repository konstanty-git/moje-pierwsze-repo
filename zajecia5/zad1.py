p = str(input())
pp = int(input())
s = str(input())
sp = int(input())
t = str(input())
tp = int(input())

def jakaocena(f, fp):
    if fp < 50:
        print(f"{f}: 2")
    elif fp > 49 and fp < 70:
        print(f"{f}: 3")
    elif fp > 69 and fp < 90:
        print(f"{f}: 4")
    elif fp > 89 and fp < 101:
        print(f"{f}: 5")

jakaocena(p, pp)
jakaocena(s, sp)
jakaocena(t, tp)