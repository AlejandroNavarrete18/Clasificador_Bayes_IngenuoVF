# Activa compatibilidad moderna de anotaciones de tipos en Python.
from __future__ import annotations

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from dataclasses import dataclass
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from typing import Dict, List, Tuple


# Declara la clase ErrorValidacion, que agrupa datos o comportamientos relacionados.
class ErrorValidacion(Exception):
    """Error controlado para mostrar mensajes claros en la interfaz."""


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase InformacionDataset, que agrupa datos o comportamientos relacionados.
class InformacionDataset:
    # Línea de código necesaria para completar el flujo del programa.
    encabezados: List[str]
    # Línea de código necesaria para completar el flujo del programa.
    registros: List[Dict[str, str]]
    # Línea de código necesaria para completar el flujo del programa.
    columna_clase: str
    # Línea de código necesaria para completar el flujo del programa.
    columnas_atributos: List[str]
    # Línea de código necesaria para completar el flujo del programa.
    tipos_atributos: Dict[str, str]  # continua | discreta
    # Línea de código necesaria para completar el flujo del programa.
    etiquetas_clase: List[str]


# Define la función o método es_decimal.
def es_decimal(value: str) -> bool:
    # Inicia un bloque protegido para capturar errores controladamente.
    try:
        # Ejecuta una llamada a función o método.
        float(str(value).strip())
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return True
    # Captura un error específico para mostrar un mensaje o aplicar una solución.
    except (ValueError, TypeError):
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return False


# Define la función o método convertir_decimal.
def convertir_decimal(value: str) -> float:
    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return float(str(value).strip())


# Define la función o método validar_dataset.
def validar_dataset(registros: List[Dict[str, str]], encabezados: List[str], columna_clase: str) -> InformacionDataset:
    """Valida dataset de entrenamiento/prueba y detecta tipos de atributos.

    Reglas principales:
    - Debe existir un atributo de clase.
    - Debe haber por lo menos una variable predictora.
    - No se aceptan valores vacíos porque el cálculo manual de probabilidades
      requiere evidencia completa por instancia.
    - Debe haber dos o más clases.
    """
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not encabezados:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El archivo no tiene encabezados.")
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not registros:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El archivo no contiene registros.")
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if columna_clase not in encabezados:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion(f"La columna de clase '{columna_clase}' no existe en el dataset.")

    # Asigna o actualiza el valor de columnas_atributos.
    columnas_atributos = [h for h in encabezados if h != columna_clase]
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not columnas_atributos:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El dataset debe tener al menos un atributo predictor además de la clase.")

    # Recorre una colección elemento por elemento.
    for i, row in enumerate(registros, start=2):
        # Recorre una colección elemento por elemento.
        for h in encabezados:
            # Asigna o actualiza el valor de value.
            value = str(row.get(h, "")).strip()
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if value == "":
                # Detiene el proceso y lanza un error controlado con un mensaje claro.
                raise ErrorValidacion(f"Valor vacío en fila {i}, columna '{h}'. Corrige el CSV o elimina esa fila.")

    # Ordena valores para mostrar resultados de forma consistente.
    etiquetas_clase = sorted({str(row[columna_clase]).strip() for row in registros})
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if len(etiquetas_clase) < 2:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El atributo de clase debe tener dos o más clases diferentes.")

    # Asigna un valor o parámetro necesario para el proceso.
    tipos_atributos: Dict[str, str] = {}
    # Recorre una colección elemento por elemento.
    for col in columnas_atributos:
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if all(es_decimal(row[col]) for row in registros):
            # Asigna o actualiza el valor de tipos_atributos[col].
            tipos_atributos[col] = "continua"
        # Ejecuta este bloque cuando las condiciones anteriores no se cumplieron.
        else:
            # Asigna o actualiza el valor de tipos_atributos[col].
            tipos_atributos[col] = "discreta"

    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return InformacionDataset(
        # Asigna o actualiza el valor de encabezados.
        encabezados=encabezados,
        # Asigna o actualiza el valor de registros.
        registros=registros,
        # Asigna o actualiza el valor de columna_clase.
        columna_clase=columna_clase,
        # Asigna o actualiza el valor de columnas_atributos.
        columnas_atributos=columnas_atributos,
        # Asigna o actualiza el valor de tipos_atributos.
        tipos_atributos=tipos_atributos,
        # Asigna o actualiza el valor de etiquetas_clase.
        etiquetas_clase=etiquetas_clase,
    # Ejecuta una llamada a función o método.
    )


# Define la función o método validar_registros_externos.
def validar_registros_externos(
    # Línea de código necesaria para completar el flujo del programa.
    registros_externos: List[Dict[str, str]],
    # Línea de código necesaria para completar el flujo del programa.
    encabezados_externos: List[str],
    # Línea de código necesaria para completar el flujo del programa.
    required_features: List[str],
    # Línea de código necesaria para completar el flujo del programa.
    columna_clase: str,
# Línea de código necesaria para completar el flujo del programa.
) -> Tuple[bool, List[str]]:
    """Valida un archivo externo de prueba.

    Devuelve si el archivo tiene clase real y la lista de encabezados.
    El archivo externo puede traer o no el atributo de clase. Si lo trae, se calculan métricas.
    """
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not encabezados_externos:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El archivo externo no tiene encabezados.")
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not registros_externos:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El archivo externo no contiene registros.")

    # Asigna o actualiza el valor de missing.
    missing = [c for c in required_features if c not in encabezados_externos]
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if missing:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El archivo externo no contiene estas columnas requeridas: " + ", ".join(missing))

    # Asigna o actualiza el valor de tiene_clase.
    tiene_clase = columna_clase in encabezados_externos
    # Asigna o actualiza el valor de columns_to_check.
    columns_to_check = list(required_features)
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if tiene_clase:
        # Agrega un nuevo elemento a una lista.
        columns_to_check.append(columna_clase)

    # Recorre una colección elemento por elemento.
    for i, row in enumerate(registros_externos, start=2):
        # Recorre una colección elemento por elemento.
        for col in columns_to_check:
            # Asigna o actualiza el valor de value.
            value = str(row.get(col, "")).strip()
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if value == "":
                # Detiene el proceso y lanza un error controlado con un mensaje claro.
                raise ErrorValidacion(f"Valor vacío en archivo externo, fila {i}, columna '{col}'.")

    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return tiene_clase, encabezados_externos


# Define la función o método validar_parametros.
def validar_parametros(porcentaje_entrenamiento: int, intervalos: int, alpha: float, seed: int) -> None:
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if porcentaje_entrenamiento <= 0 or porcentaje_entrenamiento >= 100:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El porcentaje de entrenamiento debe estar entre 1 y 99.")
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if intervalos < 2:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El número de intervalos debe ser 2 o mayor.")
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if alpha <= 0:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("Alpha de Laplace debe ser mayor que 0. Se recomienda 1.0.")
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if seed < 0:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("La semilla debe ser 0 o mayor.")
