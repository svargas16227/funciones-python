def celsius_fahrenheit(c):
    return (c * 9 / 5) + 32

c = float(input("Ingresa la temperatura en Celsius: "))
print("   En Fahrenheit:", celsius_fahrenheit(c))