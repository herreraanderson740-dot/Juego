
nombre=input("Ingrese su nombre: ")
edad= input("ingresa tu edad: ")
print(f"\nBienvenid@ al juego el ahorcado,{nombre}")
# Import random se activa la biblioteca estandar  
import random

# Lista de palabras secretas del juego
palabras = ["gato", "carro", "caramelo", "oso", "zapatos", "chicle", "mochila"]

# Dibujo del muneco del ahorcado según los errores paso a paso 
dibujo = [
    """
       -------
       |     |
             |
             |
             |
             |
      =========
    """,
    """
       -------
       |     |
       O     |p
             |
             |
             |
      =========
    """,
    """
       -------
       |     |
       O     |
       |     |
             |
             |
      =========
    """,
    """
       -------
       |     |
       O     |
      /|     |
             |
             |
      =========
    """,
    """
       -------
       |     |
       O     |
      /|\\    |
             |
             |
      =========
    """,
    """
       -------
       |     |
       O     |
      /|\\    |
      /      |
             |
      =========
    """,
    """
       -------
       |     |
       O     |
      /|\\    |
      / \\    |
             |
      =========
    """
]

# INICIO DEL JUEGO
palabra_secreta = random.choice(palabras).lower()
letras_ocultas = ["_"] * len(palabra_secreta)
max_intentos = 6
intentos = 0
letras_usadas = []

# Bucle principal según diagrama
while "_" in letras_ocultas and intentos < max_intentos:
    print(dibujo[intentos])
    print("Palabra: ", " ".join(letras_ocultas))
    #.join combina los elementos del iterabel en un solo conjunto
    print("Letras usadas:", ", ".join(letras_usadas) if letras_usadas else "Ninguna")

    # Entrada de letra
    #lower cambia las palabras mayusculas a minusculas
    #.strip borra espacios sobrantes ya sea de deracha a izquierda o viceversa
    letra = input("\nIngresa una letra: ").lower().strip()

    # .isalpha validación simple de cada o que sea la letra
    if len(letra) != 1 or not letra.isalpha():
        print("Ingresa solo una letra válida.\n")
        continue
    if letra in letras_usadas:
        print("Ya usaste esa letra. Prueba otra.\n")
        continue

