# Ashley Caroline Cera Yopasá
# 213023A_2204 - Fase 5
# Ingeniería Electrónica
# Código Fuente: autoría propia
# JUEGO: CAZADOR DE CONTRASEÑAS


import logging
import secrets
import string
from abc import ABC, abstractmethod
from pathlib import Path


# ============================================================
# REGISTRO DE EVENTOS (LOGGING)
# ============================================================

# El archivo de log se crea en la misma carpeta del programa.
ARCHIVO_LOG = Path(__file__).resolve().parent / "cazador_contraseñas.log"


# Configura el registro de eventos. Cada línea del archivo guarda
# la fecha, la hora, el nivel (INFO, WARNING, ERROR) y el mensaje.
def configurar_registro():
    registro = logging.getLogger("cazador")
    registro.setLevel(logging.INFO)
    registro.propagate = False

    if not registro.handlers:
        try:
            manejador = logging.FileHandler(ARCHIVO_LOG, encoding="utf-8")
        except OSError as error:
            # Si no se puede crear el archivo, el juego sigue sin log.
            print(f"Aviso: no se pudo crear el archivo de log ({error}).")
            manejador = logging.NullHandler()

        manejador.setFormatter(logging.Formatter(
            "%(asctime)s | %(levelname)-7s | %(message)s",
            "%Y-%m-%d %H:%M:%S"
        ))
        registro.addHandler(manejador)

    return registro


registro = configurar_registro()


# ============================================================
# EXCEPCIONES PERSONALIZADAS
# ============================================================

# Excepción base del juego: todas las demás heredan de ella,
# lo que permite capturarlas juntas cuando sea necesario.
class ErrorCazador(Exception):
    pass


# Se lanza cuando el usuario escribe algo que no es un número entero.
class EntradaNoNumericaError(ErrorCazador):
    def __init__(self, valor):
        self.valor = valor
        super().__init__(
            f"'{valor}' no es un número entero. "
            f"Escriba solo dígitos, por ejemplo: 10"
        )


# Se lanza cuando la longitud está fuera del rango permitido.
class LongitudInvalidaError(ErrorCazador):
    def __init__(self, longitud, minimo, maximo):
        self.longitud = longitud
        super().__init__(
            f"La longitud {longitud} no es válida. "
            f"Debe estar entre {minimo} y {maximo} caracteres."
        )


# Se lanza cuando la contraseña generada no cumple los requisitos.
# Guarda la contraseña y la lista de fallas encontradas.
class ContraseñaInvalidaError(ErrorCazador):
    def __init__(self, contraseña, fallas):
        self.contraseña = contraseña
        self.fallas = fallas
        super().__init__(
            "La contraseña no cumple con: " + "; ".join(fallas)
        )


# Se lanza cuando la respuesta a una pregunta de sí/no no es válida.
class OpcionInvalidaError(ErrorCazador):
    def __init__(self, opcion):
        super().__init__(
            f"'{opcion}' no es una opción válida. Responda S o N."
        )
