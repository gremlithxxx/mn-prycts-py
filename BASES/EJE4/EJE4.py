entrada = [1, 2, 2, 3, 1, 4, 3]
resultado = []

for elemento in entrada:
    if elemento not in resultado:
        resultado.append(elemento)

print(resultado)