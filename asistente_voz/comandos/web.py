# comandos/web.py
import webbrowser
import urllib.parse
from voz import hablar


def abrir_google(_texto: str):
    webbrowser.open("https://www.google.com")
    hablar("Abriendo Google.")


def buscar_en_google(texto: str):
    clave = "busca en google"
    idx = texto.find(clave)
    if idx == -1:
        hablar("No entendí qué quieres buscar en Google.")
        return

    consulta = texto[idx + len(clave) :].strip()
    if not consulta:
        hablar("Dime qué quieres que busque en Google.")
        return

    url = "https://www.google.com/search?q=" + consulta.replace(" ", "+")
    webbrowser.open(url)
    hablar(f"Buscando en Google: {consulta}.")


def abrir_youtube(_texto: str):
    webbrowser.open("https://www.youtube.com")
    hablar("Abriendo YouTube.")


def buscar_en_youtube(texto: str):
    """
    Abre los resultados de búsqueda de YouTube sin reproducir nada.
    Ejemplos:
      - 'busca en youtube metabolismo del glucogeno'
      - 'buscar en youtube cumbia peruana'
      - 'buscame en youtube musica para estudiar'
    """
    texto = texto.lower()
    claves = [
        "busca en youtube",
        "buscar en youtube",
        "búscame en youtube",
        "buscame en youtube",
    ]

    consulta = None
    for clave in claves:
        if clave in texto:
            consulta = texto.split(clave, 1)[1].strip()
            break

    if not consulta:
        hablar("No entendí qué quieres buscar en YouTube.")
        return

    query = urllib.parse.quote(consulta)
    url = f"https://www.youtube.com/results?search_query={query}"
    webbrowser.open(url)
    hablar(f"Buscando en YouTube: {consulta}.")
