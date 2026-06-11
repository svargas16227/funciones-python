def potencia(base, exponente):
    if exponente == 0:
        return 1
    return base * potencia(base, exponente - 1)

base = int(input("Ingresa la base: "))
exp  = int(input("Ingresa el exponente: "))
print("Resultado:", potencia(base, exp))
