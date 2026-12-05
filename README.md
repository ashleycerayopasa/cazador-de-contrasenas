# Cazador de Contraseñas

Juego interactivo en Python desarrollado para la **Fase 5 – Entrega proyecto de software** del curso **Programación (213023)** de la Universidad Nacional Abierta y a Distancia (UNAD).

- **Estudiante:** Ashley Caroline Cera Yopasá
- **Grupo:** 213023_571
- **Tutor:** Fabián Augusto Ávila Orjuela

## Descripción

El jugador asume el rol de un cazador que genera contraseñas aleatorias para abrir cofres. Cada contraseña debe cumplir:

- Longitud definida por el usuario (mínimo 8 caracteres).
- Al menos una mayúscula, una minúscula, un número y un carácter especial (`¿¡?=)(/¨*+-%&$#!`).
- Ningún carácter repetido.

| Cofre | Puntos | Cuándo se abre |
|---|---|---|
| Común | +10 | Contraseña válida |
| Raro | +25 | Contraseña válida |
| Legendario | +50 | Contraseña válida |
| Maldito | −20 | Contraseña inválida |

## Conceptos aplicados

- Clases `Contraseña`, `Cofre` (abstracta, con subclases) y `JuegoCazador`.
- Herencia, polimorfismo, encapsulamiento y sobrecarga de métodos especiales.
- Excepciones personalizadas encadenadas con `raise ... from error`.
- Registro de eventos con el módulo `logging` en `cazador_contraseñas.log`.

## Ejecución

Requiere Python 3.8 o superior y no necesita librerías externas.

```bash
python FASE_5_Ashley_Cera.py
```

Al terminar la partida, el archivo `cazador_contraseñas.log` queda en la misma carpeta con el registro de los eventos.
