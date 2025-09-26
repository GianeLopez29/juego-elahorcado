# 🎮 Juego del Ahorcado

Un juego clásico del ahorcado implementado en Python con interfaz de consola.

## 📋 Descripción

El ahorcado es un juego de adivinanzas donde debes descubrir una palabra secreta letra por letra. Tienes 6 intentos antes de que se complete el dibujo del ahorcado.

## 🚀 Cómo ejecutar

```bash
python ahorcado.py
```

## 🎯 Cómo jugar

1. El juego selecciona una palabra aleatoria
2. Se muestra la palabra con guiones bajos (`_ _ _ _ _`)
3. Ingresa una letra cuando se te solicite
4. Si la letra está en la palabra, se revela en su posición
5. Si la letra no está, se dibuja una parte del ahorcado
6. **Ganas** si adivinas toda la palabra antes de completar el dibujo
7. **Pierdes** si se completa el dibujo del ahorcado (6 errores)

## ✨ Características

- 🎲 **15 palabras** relacionadas con programación y tecnología
- 🎨 **Dibujo ASCII** del ahorcado que se actualiza con cada error
- ✅ **Validación** de entrada (solo letras, sin repeticiones)
- 🔄 **Opción de repetir** el juego
- 📊 **Contador** de intentos restantes
- 📝 **Historial** de letras incorrectas

## 🎪 Ejemplo de juego

```
¡Bienvenido al juego del Ahorcado!
La palabra tiene 6 letras

========================================
           --------
           |      |
           |      
           |    
           |      
           |     
           -

Palabra: _ _ _ _ _ _
Letras incorrectas: 
Intentos restantes: 6

Ingresa una letra: P
¡Correcto! La letra 'P' está en la palabra.
```

## 🛠️ Requisitos

- Python 3.6 o superior
- No requiere librerías externas

## 📁 Estructura del proyecto

```
nerdearla/
├── ahorcado.py    # Código principal del juego
└── README.md      # Este archivo
```

## 🎮 Palabras incluidas

El juego incluye palabras relacionadas con:
- Programación (python, codigo, algoritmo)
- Tecnología (computadora, internet, software)
- Desarrollo (funcion, variable, bucle)

---

¡Diviértete jugando y mejorando tus habilidades de adivinanza! 🎉