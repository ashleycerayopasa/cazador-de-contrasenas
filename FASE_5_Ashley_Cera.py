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


# ============================================================
# CLASE CONTRASEÑA
# ============================================================

# Clase Contraseña: se encarga de generar y validar contraseñas.
class Contraseña:

    # Grupos de caracteres que exige el enunciado.
    MAYUSCULAS = string.ascii_uppercase
    MINUSCULAS = string.ascii_lowercase
    NUMEROS = string.digits
    ESPECIALES = "¿¡?=)(/¨*+-%&$#!"

    # Conjunto total del que se eligen los caracteres (78 en total).
    CARACTERES = MAYUSCULAS + MINUSCULAS + NUMEROS + ESPECIALES

    # Límites de longitud: el mínimo lo fija el enunciado y el máximo
    # es la cantidad de caracteres distintos disponibles, ya que una
    # contraseña más larga obligatoriamente repetiría alguno.
    LONGITUD_MINIMA = 8
    LONGITUD_MAXIMA = len(CARACTERES)

    # Generador aleatorio del sistema operativo: su secuencia no se
    # puede predecir, a diferencia de random.random().
    _azar = secrets.SystemRandom()

    def __init__(self, longitud):
        self._longitud = self.validar_longitud(longitud)
        self._valor = self._generar()

    # Verifica que la longitud sea un entero dentro del rango permitido.
    @classmethod
    def validar_longitud(cls, longitud):
        if not cls.LONGITUD_MINIMA <= longitud <= cls.LONGITUD_MAXIMA:
            raise LongitudInvalidaError(
                longitud, cls.LONGITUD_MINIMA, cls.LONGITUD_MAXIMA
            )
        return longitud

    # Genera la contraseña: cada posición se escoge al azar y de forma
    # independiente entre los 78 caracteres, sin ningún orden fijo.
    # Por eso la contraseña puede salir válida o inválida: ahí está
    # el reto del cazador.
    def _generar(self):
        return "".join(
            self._azar.choice(self.CARACTERES)
            for _ in range(self._longitud)
        )

    # Revisa cada requisito y devuelve la lista de los que no se cumplen.
    def revisar_requisitos(self):
        fallas = []

        if len(self._valor) < self.LONGITUD_MINIMA:
            fallas.append(
                f"tener mínimo {self.LONGITUD_MINIMA} caracteres"
            )

        if not any(c in self.MAYUSCULAS for c in self._valor):
            fallas.append("al menos una letra mayúscula")

        if not any(c in self.MINUSCULAS for c in self._valor):
            fallas.append("al menos una letra minúscula")

        if not any(c in self.NUMEROS for c in self._valor):
            fallas.append("al menos un número")

        if not any(c in self.ESPECIALES for c in self._valor):
            fallas.append("al menos un carácter especial")

        repetidos = sorted(
            {c for c in self._valor if self._valor.count(c) > 1}
        )
        if repetidos:
            fallas.append(
                "no repetir caracteres (se repite: "
                + " ".join(repetidos) + ")"
            )

        return fallas

    # Valida la contraseña: si tiene fallas lanza la excepción
    # ContraseñaInvalidaError para que el juego decida qué hacer.
    def validar(self):
        fallas = self.revisar_requisitos()
        if fallas:
            raise ContraseñaInvalidaError(self._valor, fallas)
        return True

    # Calcula la calidad (0 a 100) según la longitud y la cantidad
    # de caracteres especiales. A mayor calidad, mejores cofres.
    def calcular_calidad(self):
        especiales = sum(1 for c in self._valor if c in self.ESPECIALES)
        return min(100, self._longitud * 4 + especiales * 5)

    # Propiedades de solo lectura (encapsulamiento).
    @property
    def valor(self):
        return self._valor

    @property
    def longitud(self):
        return self._longitud

    # Sobrecarga de métodos especiales: permiten usar print() y len()
    # directamente sobre el objeto.
    def __str__(self):
        return self._valor

    def __len__(self):
        return self._longitud


# ============================================================
# JERARQUÍA DE COFRES (HERENCIA Y POLIMORFISMO)
# ============================================================

# Clase Cofre: clase base abstracta de todos los cofres.
class Cofre(ABC):

    def __init__(self, tipo, puntos):
        self._tipo = tipo
        self._puntos = puntos

    # Abre el cofre y devuelve los puntos que otorga (o resta).
    def abrir(self):
        return self._puntos

    # Método polimórfico: cada tipo de cofre muestra su propio mensaje.
    @abstractmethod
    def mensaje(self):
        pass

    @property
    def tipo(self):
        return self._tipo

    # Sobrecarga de __str__ para describir el cofre con print().
    def __str__(self):
        signo = "+" if self._puntos >= 0 else ""
        return f"Cofre {self._tipo} ({signo}{self._puntos} puntos)"

    # Elige un cofre positivo al azar. Las probabilidades dependen de
    # la calidad de la contraseña: más calidad, más opción de cofres
    # raros y legendarios.
    @staticmethod
    def elegir_aleatorio(calidad):
        if calidad >= 75:
            pesos = [20, 40, 40]
        elif calidad >= 50:
            pesos = [45, 40, 15]
        else:
            pesos = [70, 25, 5]

        tipos = [CofreComun, CofreRaro, CofreLegendario]
        clase = Contraseña._azar.choices(tipos, weights=pesos)[0]
        return clase()


class CofreComun(Cofre):
    def __init__(self):
        super().__init__("Común", 10)

    def mensaje(self):
        return "Un cofre de madera se abre. Algo es algo."


class CofreRaro(Cofre):
    def __init__(self):
        super().__init__("Raro", 25)

    def mensaje(self):
        return "Un cofre de plata brilla al abrirse. ¡Buen hallazgo!"


class CofreLegendario(Cofre):
    def __init__(self):
        super().__init__("Legendario", 50)

    def mensaje(self):
        return "¡Un cofre de oro! El tesoro legendario es tuyo."


class CofreMaldito(Cofre):
    def __init__(self):
        super().__init__("Maldito", -20)

    def mensaje(self):
        return "La cerradura rechaza la clave... ¡El cofre estaba maldito!"
