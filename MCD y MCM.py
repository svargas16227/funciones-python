def mcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def mcm(a, b):
    return abs(a * b) // mcd(a, b)

#calcule el mínimo común múltiplo (mcm)
a = int(input("Ingresa el primer número: "))
b = int(input("Ingresa el segundo número: "))
print("MCD:", mcd(a, b))
print("MCM:", mcm(a, b))
