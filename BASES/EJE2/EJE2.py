n = input("Dame un enunciado> ")

a=0
e=0
i=0
o=0
u=0

for letra in n:
    if letra == "a":
        a += 1
    elif letra == "e":
        e += 1
    elif letra == "i":
            i += 1
    elif letra == "o":
            o += 1
    elif letra == "u":
            u += 1

print ("Hay", a, "de A's")
print ("Hay", e, "de E's")
print ("Hay", i, "de I's")
print ("Hay", u, "de O's")