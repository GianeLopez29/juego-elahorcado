import random

def obtener_palabra():
    palabras = [
        "python", "programacion", "computadora", "juego", "ahorcado",
        "desarrollo", "codigo", "software", "tecnologia", "internet",
        "algoritmo", "variable", "funcion", "bucle", "condicional"
    ]
    return random.choice(palabras).upper()

def mostrar_ahorcado(intentos):
    etapas = [
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / 
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |      
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|
           |      |
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |      |
           |      |
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |    
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      
           |    
           |      
           |     
           -
        """
    ]
    return etapas[intentos]

def mostrar_palabra(palabra, letras_adivinadas):
    resultado = ""
    for letra in palabra:
        if letra in letras_adivinadas:
            resultado += letra + " "
        else:
            resultado += "_ "
    return resultado.strip()

def jugar_ahorcado():
    palabra = obtener_palabra()
    letras_adivinadas = set()
    letras_incorrectas = set()
    intentos_restantes = 6
    
    print("¡Bienvenido al juego del Ahorcado!")
    print(f"La palabra tiene {len(palabra)} letras")
    
    while intentos_restantes > 0:
        print("\n" + "="*40)
        print(mostrar_ahorcado(intentos_restantes))
        print(f"Palabra: {mostrar_palabra(palabra, letras_adivinadas)}")
        print(f"Letras incorrectas: {', '.join(sorted(letras_incorrectas))}")
        print(f"Intentos restantes: {intentos_restantes}")
        
        # Verificar si ganó
        if all(letra in letras_adivinadas for letra in palabra):
            print(f"\n¡Felicidades! Has adivinado la palabra: {palabra}")
            break
        
        # Pedir letra
        letra = input("\nIngresa una letra: ").upper()
        
        # Validar entrada
        if len(letra) != 1 or not letra.isalpha():
            print("Por favor, ingresa solo una letra válida.")
            continue
        
        if letra in letras_adivinadas or letra in letras_incorrectas:
            print("Ya has usado esa letra. Intenta con otra.")
            continue
        
        # Verificar letra
        if letra in palabra:
            letras_adivinadas.add(letra)
            print(f"¡Correcto! La letra '{letra}' está en la palabra.")
        else:
            letras_incorrectas.add(letra)
            intentos_restantes -= 1
            print(f"Incorrecto. La letra '{letra}' no está en la palabra.")
    
    else:
        print("\n" + "="*40)
        print(mostrar_ahorcado(0))
        print(f"¡Game Over! La palabra era: {palabra}")
    
    # Preguntar si quiere jugar de nuevo
    if input("\n¿Quieres jugar otra vez? (s/n): ").lower() == 's':
        jugar_ahorcado()

if __name__ == "__main__":
    jugar_ahorcado()