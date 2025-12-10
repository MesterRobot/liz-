# main.py
from voz import escuchar, hablar
from procesador import procesar_comando


def main():
    hablar(
        "Hola, soy tu asistente por voz en modo prototipo. Habla cuando escuches silencio."
    )
    activo = True

    while activo:
        texto = escuchar()
        if texto is None:
            # No se entendió nada; volvemos a escuchar
            continue

        activo = procesar_comando(texto)


if __name__ == "__main__":
    main()
