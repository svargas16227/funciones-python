def invertir(cadena):
    if len(cadena) == 0:
        return ""
    return invertir(cadena[1:]) + cadena[0]

cadena = input("Ingresa una cadena para invertir: ")
print("Cadena invertida:", invertir(cadena))
