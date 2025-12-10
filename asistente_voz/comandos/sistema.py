# comandos/sistema.py
import datetime
import os
from pathlib import Path
from voz import hablar


def decir_hora(_texto: str):
    ahora = datetime.datetime.now()
    hora = ahora.strftime("%H:%M")
    hablar(f"Son las {hora}.")


def decir_fecha(_texto: str):
    hoy = datetime.datetime.now()
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    meses = [
        "enero",
        "febrero",
        "marzo",
        "abril",
        "mayo",
        "junio",
        "julio",
        "agosto",
        "septiembre",
        "octubre",
        "noviembre",
        "diciembre",
    ]
    dia_semana = dias[hoy.weekday()]
    dia = hoy.day
    mes = meses[hoy.month - 1]
    año = hoy.year
    hablar(f"Hoy es {dia_semana} {dia} de {mes} de {año}.")


def abrir_documentos(_texto: str):
    documentos = Path.home() / "Documents"
    if documentos.exists():
        os.startfile(documentos)
        hablar("Abriendo tu carpeta de Documentos.")
    else:
        hablar("No encuentro la carpeta de Documentos en esta computadora.")


def abrir_musica(_texto: str):
    musica = Path.home() / "Music"
    if musica.exists():
        os.startfile(musica)
        hablar("Abriendo tu carpeta de Música.")
    else:
        hablar("No encuentro la carpeta de Música en esta computadora.")
