def maximo_de_tres(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    return c

a = float(input("Ingresa el primer número: "))
b = float(input("Ingresa el segundo número: "))
c = float(input("Ingresa el tercer número: "))
print("El máximo es:", maximo_de_tres(a, b, c))
