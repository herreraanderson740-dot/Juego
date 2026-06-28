
nombre=input("Ingrese su nombre: ")
edad= input("ingresa tu edad: ")
print(f"\nBienvenid@ al juego el ahorcado,{nombre}")
# Import random se activa la biblioteca estandar  
import random

def iniciar_juego():
    # ÚNICA estructura que agrupa todo: SIN VARIABLES SUELTAS
    datos = {
        "palabras": ["carro", "quito", "caramelo", "mochila", "futbol", "vaso", "celular","television"],
        "palabra_secreta": "",
        "letras_descubiertas": [],
        "letras_usadas": [],
        "intentos": 6,
        "dibujo": [
            """
               ----
               |  |
               |
               |
               |
               ----
            """,
            """
               ----
               |  |
               |  O
               |
               |
               ----
            """,
            """
               ----
               |  |
               |  O
               |  |
               |
               ----
            """,
            """
               ----
               |  |
               |  O
               | /|
               |
               ----
            """,
            """
               ----
               |  |
               |  O
               | /|\\
               |
               ----
            """,
            """
               ----
               |  |
               |  O
               | /|\\
               | /
               ----
            """,
            """
               ----
               |  |
               |  O
               | /|\\
               | / \\
               ----
            """
        ]
    }
    # Preparar inicio
    datos["palabra_secreta"] = random.choice(datos["palabras"])
    datos["letras_descubiertas"] = ["_"] * len(datos["palabra_secreta"])
    return datos

#Agrupa un conjunto de instrucciones que realizan una tarea específica

def mostrar_estado(d):
    print(d["dibujo"][6 - d["intentos"]])
    #.join une los elementos de una lista
    print("Palabra:", " ".join(d["letras_descubiertas"]))
    print("Letras usadas:", d["letras_usadas"])
    print("Intentos restantes:", d["intentos"], "\n")


def pedir_letra(d):
    while True:
        #cambia automáticamente todo a minúscula,
        letra = input("Ingresa una letra: ").lower()
        if len(letra) == 1 and letra.isalpha() and letra not in d["letras_usadas"]:
            return letra
        print("Entrada inválida o ya usada. Intenta otra.")


def actualizar(letra, d):
    d["letras_usadas"].append(letra)
    if letra in d["palabra_secreta"]:
        for pos, car in enumerate(d["palabra_secreta"]):
            if car == letra:
                d["letras_descubiertas"][pos] = letra
    else:
        d["intentos"] -= 1


def fin_del_juego(d):
    if "_" not in d["letras_descubiertas"]:
        print(" :) ¡GANASTE! La palabra era:", d["palabra_secreta"])
        return True
    if d["intentos"] == 0:
        print(":(  PERDISTE. La palabra era:", d["palabra_secreta"])
        return True
    return False


def jugar():
    estado = iniciar_juego()
    print("=== JUEGO DEL AHORCADO ===")
    while True:
        mostrar_estado(estado)
        letra = pedir_letra(estado)
        actualizar(letra, estado)
        if fin_del_juego(estado):
            break

#aquí empieza realmente el programa
if __name__ == "__main__":
    jugar()