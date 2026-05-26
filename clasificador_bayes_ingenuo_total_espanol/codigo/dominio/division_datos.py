# Activa compatibilidad moderna de anotaciones de tipos en Python.
from __future__ import annotations

# Importa un módulo necesario para que este archivo pueda trabajar.
import random
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from typing import Dict, List, Tuple

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from .validadores import ErrorValidacion


# Define la función o método division_simple_estratificada.
def division_simple_estratificada(
    # Línea de código necesaria para completar el flujo del programa.
    registros: List[Dict[str, str]],
    # Línea de código necesaria para completar el flujo del programa.
    columna_clase: str,
    # Línea de código necesaria para completar el flujo del programa.
    porcentaje_entrenamiento: int,
    # Asigna un valor o parámetro necesario para el proceso.
    seed: int = 76,
# Línea de código necesaria para completar el flujo del programa.
) -> Tuple[List[Dict[str, str]], List[Dict[str, str]]]:
    """Validación simple configurable X% / 100-X%.

    La división se hace de forma manual y estratificada para conservar clases en
    entrenamiento y prueba cuando el dataset lo permite. No usa sklearn.
    """
    # Asigna un valor o parámetro necesario para el proceso.
    grouped: Dict[str, List[Dict[str, str]]] = {}
    # Recorre una colección elemento por elemento.
    for row in registros:
        # Agrega un nuevo elemento a una lista.
        grouped.setdefault(str(row[columna_clase]).strip(), []).append(row)

    # Recorre una colección elemento por elemento.
    for etiqueta, items in grouped.items():
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if len(items) < 2:
            # Detiene el proceso y lanza un error controlado con un mensaje claro.
            raise ErrorValidacion(
                # Línea de código necesaria para completar el flujo del programa.
                f"La clase '{etiqueta}' tiene menos de 2 registros. Para validar con el mismo dataset "
                # Línea de código necesaria para completar el flujo del programa.
                "se necesita al menos uno para entrenamiento y uno para prueba."
            # Ejecuta una llamada a función o método.
            )

    # Asigna o actualiza el valor de rnd.
    rnd = random.Random(seed)
    # Asigna un valor o parámetro necesario para el proceso.
    entrenamiento: List[Dict[str, str]] = []
    # Asigna un valor o parámetro necesario para el proceso.
    prueba: List[Dict[str, str]] = []

    # Recorre una colección elemento por elemento.
    for _, items in grouped.items():
        # Asigna o actualiza el valor de shuffled.
        shuffled = list(items)
        # Ejecuta una llamada a función o método.
        rnd.shuffle(shuffled)
        # Obtiene la cantidad de elementos para validar o calcular.
        raw_count = len(shuffled) * (porcentaje_entrenamiento / 100)
        # Asigna o actualiza el valor de train_count.
        train_count = int(round(raw_count))
        # Obtiene la cantidad de elementos para validar o calcular.
        train_count = max(1, min(train_count, len(shuffled) - 1))
        # Ejecuta una llamada a función o método.
        entrenamiento.extend(shuffled[:train_count])
        # Ejecuta una llamada a función o método.
        prueba.extend(shuffled[train_count:])

    # Ejecuta una llamada a función o método.
    rnd.shuffle(entrenamiento)
    # Ejecuta una llamada a función o método.
    rnd.shuffle(prueba)

    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not entrenamiento or not prueba:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("La división no generó datos suficientes de entrenamiento y prueba.")

    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return entrenamiento, prueba
