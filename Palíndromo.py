def invertir(cadena):
    if len(cadena) == 0:
        return ""
    return invertir(cadena[1:]) + cadena[0]
 
def es_palindromo(cadena):
    return cadena == invertir(cadena)
 
cadena = input("Ingresa una cadena para saber si es palíndromo: ")
print("Palíndromo?:", es_palindromo(cadena))
#palabra, frase que se lee exactamente igual tanto de izquierda a derecha como de derecha a izquierda