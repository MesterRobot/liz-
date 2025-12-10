# voz.py
import speech_recognition as sr
import pyttsx3

# Inicializar motor de voz
_engine = pyttsx3.init()
_recognizer = sr.Recognizer()
_mic = sr.Microphone()


def hablar(texto: str):
    """Lee en voz alta el texto que se le pasa."""
    print(f"Asistente: {texto}")
    _engine.say(texto)
    _engine.runAndWait()


def escuchar() -> str | None:
    """
    Escucha por el micrófono y devuelve el texto reconocido en minúsculas.
    Devuelve None si no se entendió o si hay error.
    """
    with _mic as source:
        print("\n[Esperando comando por voz...]")
        _recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = _recognizer.listen(source, phrase_time_limit=6)

    try:
        texto = _recognizer.recognize_google(audio, language="es-PE")
        print(f"Tú: {texto}")
        return texto.lower()
    except sr.UnknownValueError:
        print("No entendí lo que dijiste.")
        return None
    except sr.RequestError:
        print("Error con el servicio de reconocimiento de voz.")
        return None
