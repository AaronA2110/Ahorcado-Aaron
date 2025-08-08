import random

# Dibujos del ahorcado
stages = [
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """
]

# Lista de palabras
lista_palabras = ["python", "programacion", "desarrollo", "juego", "ahorcado", "computadora", "algoritmo"]

# Escoger palabra secreta
palabra_secreta = random.choice(lista_palabras)
letras_adivinadas = []
letras_usadas = []
vidas = len(stages) - 1  # Total de intentos según etapas

print("====== BIENVENIDO AL JUEGO DEL AHORCADO ======")
print(f"La palabra tiene {len(palabra_secreta)} letras.")
print(f"Tienes {vidas} vidas.\n")

def mostrar_palabra():
    return " ".join([letra if letra in letras_adivinadas else "_" for letra in palabra_secreta])

# Bucle principal
while vidas > 0:
    print(stages[vidas])
    print("Palabra:", mostrar_palabra())
    print(f"Letras usadas: {', '.join(sorted(letras_usadas))}")
    letra = input("Ingresa una letra: ").lower()

    # Validaciones
    if not letra.isalpha() or len(letra) != 1:
        print("⚠️ Ingresa solo una letra válida.\n")
        continue
    if letra in letras_usadas:
        print("⛔ Ya usaste esa letra. Intenta otra.\n")
        continue

    letras_usadas.append(letra)

    if letra in palabra_secreta:
        letras_adivinadas.append(letra)
        print("✅ ¡Correcto!\n")
    else:
        vidas -= 1
        print(f"❌ Incorrecto. Te quedan {vidas} vidas.\n")

    # Verificar victoria
    if all(letra in letras_adivinadas for letra in palabra_secreta):
        print("🎉 ¡Felicidades! Has adivinado la palabra:", palabra_secreta)
        break
else:
    print(stages[0])
    print("💀 ¡Has perdido! La palabra era:", palabra_secreta)