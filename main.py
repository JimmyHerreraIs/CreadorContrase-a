#Generar un contraseña segura segun la longitud solicitada por el usuario
import string
import random

# Ponemos a disposición todos los caracteres
letras = string.ascii_letters
numeros = string.digits
simbolos = string.punctuation

# Suma de todos los caracteres
caracteres_usar = letras + numeros + simbolos

def generar_contraseña():
    while True:
        try:
            longitud = int(input("¿Cuántos caracteres quieres que tenga tu contraseña? "))
            if longitud > 0:
                break
            else:#En caso de que sea negativo
                print("Por favor, ingresa un número positivo: ")
        except ValueError:#Capturamos el error de una letra o numero flotante 
            print("Ingresa un número entero válido: ")

    # Creamos la contraseña
    contraseña = "".join(random.choice(caracteres_usar) for _ in range(longitud))
    
    # Imprimimos la contraseña
    print(f"\n Tu contraseña es: {contraseña}")
    print("**** Por tu seguridad, no la compartas ****")

# Llamamos a la función solo si el archivo se ejecuta directamente
if __name__ == "__main__":
    generar_contraseña()
