# procesador.py
from voz import hablar
from comandos import sistema, web, calculadora


def procesar_comando(texto: str) -> bool:
    """
    Recibe el texto reconocido y decide qué función ejecutar.
    Devuelve False si se debe terminar el asistente.
    """

    t = texto.lower()

    # ---- SALIDA ----
    if any(
        pal in t for pal in ["salir", "apágate", "apagate", "chao", "adiós", "adios"]
    ):
        hablar("Listo, me desconecto. Hasta luego.")
        return False

    # ---- SISTEMA ----
    if "hora" in t:
        sistema.decir_hora(t)
    elif "qué día es" in t or "fecha" in t:
        sistema.decir_fecha(t)
    elif "abre mis documentos" in t or "abre documentos" in t:
        sistema.abrir_documentos(t)
    elif "abre mi música" in t or "abre música" in t:
        sistema.abrir_musica(t)

    # ---- WEB ----
    elif "abre google" in t:
        web.abrir_google(t)

    elif "busca en google" in t:
        web.buscar_en_google(t)

    # SOLO BUSCAR EN YOUTUBE (NO REPRODUCIR)
    elif any(
        frase in t
        for frase in [
            "busca en youtube",
            "buscar en youtube",
            "búscame en youtube",
            "buscame en youtube",
        ]
    ):
        web.buscar_en_youtube(t)

    elif "abre youtube" in t:
        web.abrir_youtube(t)

    # ---- CALCULADORA ----
    elif "potencia" in t or "elevado a" in t or "a la" in t:
        calculadora.calcular_potencia(t)
    elif "suma" in t or "sumar" in t:
        calculadora.sumar(t)
    elif "resta" in t or "restar" in t:
        calculadora.restar(t)

    else:
        hablar(
            "Todavía no tengo un comando para eso. Pídeme por ejemplo la hora, la fecha, una búsqueda en Google o una potencia."
        )

    return True
