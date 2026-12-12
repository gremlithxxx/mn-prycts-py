from collections import Counter

def vacio(a):
    if a.isspace() or a == "":
        return True
    else:
        a=a.lower().replace(" ","")
        return False

def son(a,b):
    if vacio(a) == True or vacio(b) == True:
        return "Cadenas vacias"
    else:
        if Counter(a) == Counter(b):
            return"Son anagramas"
        else:
            return "No son anagramas"

a = input("Dame una palabra> ")
b = input("Dame otra palabra> ")

print(son(a,b))