n = input("Dame una palabra> ").lower()
l = n[::-1]

if n==l:
    print("Es un palíndromo")
else:
    print("No es un palíndromo")