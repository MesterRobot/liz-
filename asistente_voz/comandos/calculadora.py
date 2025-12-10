# comandos/calculadora.py
import re
from voz import hablar


def _extraer_numeros(texto: str, cantidad: int = 2):
    """
    Extrae 'cantidad' números enteros del texto.
    Devuelve lista de enteros o None si no hay suficientes.
    """
    encontrados = re.findall(r"-?\d+", texto)
    if len(encontrados) < cantidad:
        return None
    return [int(x) for x in encontrados[:cantidad]]


def calcular_potencia(texto: str):
    """
    Calcula base ** exponente a partir de lo que diga el usuario.
    Ejemplos de frases:
    - 'calcula 2 elevado a la 5'
    - 'potencia 3 4'
    - '3 a la 4'
    """
    nums = _extraer_numeros(texto, cantidad=2)
    if nums is None:
        hablar("Necesito dos números para la potencia: la base y el exponente.")
        return

    base, exponente = nums
    resultado = base**exponente

    # Explicamos brevemente el cálculo
    # Ejemplo: 2^3 = 2×2×2 = 8
    explicacion = f"{base} elevado a la {exponente} es {resultado}."
    hablar(explicacion)


def sumar(texto: str):
    """
    Suma dos números en el texto.
    Ejemplo: 'suma 5 y 7' -> 12
    """
    nums = _extraer_numeros(texto, cantidad=2)
    if nums is None:
        hablar("Necesito dos números para sumar.")
        return
    a, b = nums
    resultado = a + b
    hablar(f"La suma de {a} y {b} es {resultado}.")


def restar(texto: str):
    """
    Resta dos números en el texto.
    Ejemplo: 'resta 10 menos 3' -> 7
    """
    nums = _extraer_numeros(texto, cantidad=2)
    if nums is None:
        hablar("Necesito dos números para restar.")
        return
    a, b = nums
    resultado = a - b
    hablar(f"La resta de {a} menos {b} es {resultado}.")
