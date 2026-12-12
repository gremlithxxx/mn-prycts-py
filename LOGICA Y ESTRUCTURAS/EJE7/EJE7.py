def fibo(n):
    if n<=0:
        return []
    resultado = []
    a,b= 0,1
    for i in range(n):
        resultado.append(a)
        a,b = b,a+b
        pass
    return resultado

x = int(input("Ingrese un numero> "))
if x < 50:
    x = x-40
    print(fibo(x))
else:
    print(fibo(x))