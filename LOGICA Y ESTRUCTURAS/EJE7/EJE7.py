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

def fib_reb(n):
    if n <= 0:
        return []
    return [fib(i) for i in range(n)]

def fib(n):
    if n<=1:
        return n
    return fib(n-1) + fib(n-2)

x = int(input("Ingrese un numero> "))

## 5
# print(fibo(x))
print(fib_reb(x))