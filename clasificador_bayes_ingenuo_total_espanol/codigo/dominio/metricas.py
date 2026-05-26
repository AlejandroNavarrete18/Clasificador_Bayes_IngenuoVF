# Activa compatibilidad moderna de anotaciones de tipos en Python.
from __future__ import annotations

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from dataclasses import dataclass
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from typing import Dict, List, Sequence


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase MetricaClase, que agrupa datos o comportamientos relacionados.
class MetricaClase:
    # Línea de código necesaria para completar el flujo del programa.
    etiqueta: str
    # Calcula o muestra una métrica de evaluación del modelo.
    precision: float
    # Calcula o muestra una métrica de evaluación del modelo.
    recall: float
    # Calcula o muestra una métrica de evaluación del modelo.
    especificidad: float
    # Calcula o muestra una métrica de evaluación del modelo.
    f1: float
    # Línea de código necesaria para completar el flujo del programa.
    soporte: int


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase ResultadoMetricas, que agrupa datos o comportamientos relacionados.
class ResultadoMetricas:
    # Línea de código necesaria para completar el flujo del programa.
    etiquetas: List[str]
    # Construye o muestra la matriz de confusión.
    matriz: List[List[int]]
    # Línea de código necesaria para completar el flujo del programa.
    por_clase: List[MetricaClase]
    # Línea de código necesaria para completar el flujo del programa.
    exactitud: float
    # Calcula o muestra una métrica de evaluación del modelo.
    macro_precision: float
    # Línea de código necesaria para completar el flujo del programa.
    macro_sensibilidad: float
    # Calcula o muestra una métrica de evaluación del modelo.
    macro_especificidad: float
    # Calcula o muestra una métrica de evaluación del modelo.
    macro_f1: float
    # Línea de código necesaria para completar el flujo del programa.
    total: int


# Define la función o método division_segura.
def division_segura(numerador: float, denominador: float) -> float:
    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return numerador / denominador if denominador else 0.0


# Define la función o método matriz_confusion_manual.
def matriz_confusion_manual(clases_reales: Sequence[str], clases_predichas: Sequence[str], etiquetas: Sequence[str]) -> List[List[int]]:
    # Asigna o actualiza el valor de posiciones.
    posiciones = {etiqueta: i for i, etiqueta in enumerate(etiquetas)}
    # Construye o muestra la matriz de confusión.
    matriz = [[0 for _ in etiquetas] for _ in etiquetas]
    # Recorre una colección elemento por elemento.
    for real, predicha in zip(clases_reales, clases_predichas):
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if real in posiciones and predicha in posiciones:
            # Construye o muestra la matriz de confusión.
            matriz[posiciones[real]][posiciones[predicha]] += 1
    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return matriz


# Define la función o método calcular_metricas.
def calcular_metricas(clases_reales: Sequence[str], clases_predichas: Sequence[str], etiquetas: Sequence[str]) -> ResultadoMetricas:
    # Usa las métricas calculadas manualmente, sin sklearn.
    matriz = matriz_confusion_manual(clases_reales, clases_predichas, etiquetas)
    # Construye o muestra la matriz de confusión.
    total = sum(sum(row) for row in matriz)
    # Obtiene la cantidad de elementos para validar o calcular.
    correctos = sum(matriz[i][i] for i in range(len(etiquetas)))
    # Asigna o actualiza el valor de exactitud.
    exactitud = division_segura(correctos, total)
    # Asigna un valor o parámetro necesario para el proceso.
    por_clase: List[MetricaClase] = []

    # Recorre una colección elemento por elemento.
    for i, etiqueta in enumerate(etiquetas):
        # Construye o muestra la matriz de confusión.
        tp = matriz[i][i]
        # Obtiene la cantidad de elementos para validar o calcular.
        fn = sum(matriz[i][j] for j in range(len(etiquetas)) if j != i)
        # Obtiene la cantidad de elementos para validar o calcular.
        fp = sum(matriz[j][i] for j in range(len(etiquetas)) if j != i)
        # Asigna o actualiza el valor de tn.
        tn = total - tp - fn - fp
        # Calcula o muestra una métrica de evaluación del modelo.
        precision = division_segura(tp, tp + fp)
        # Calcula o muestra una métrica de evaluación del modelo.
        recall = division_segura(tp, tp + fn)
        # Calcula o muestra una métrica de evaluación del modelo.
        especificidad = division_segura(tn, tn + fp)
        # Calcula o muestra una métrica de evaluación del modelo.
        f1 = division_segura(2 * precision * recall, precision + recall)
        # Construye o muestra la matriz de confusión.
        soporte = sum(matriz[i])
        # Agrega un nuevo elemento a una lista.
        por_clase.append(MetricaClase(etiqueta, precision, recall, especificidad, f1, soporte))

    # Obtiene la cantidad de elementos para validar o calcular.
    conteo = len(por_clase) or 1
    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return ResultadoMetricas(
        # Asigna o actualiza el valor de etiquetas.
        etiquetas=list(etiquetas),
        # Construye o muestra la matriz de confusión.
        matriz=matriz,
        # Asigna o actualiza el valor de por_clase.
        por_clase=por_clase,
        # Asigna o actualiza el valor de exactitud.
        exactitud=exactitud,
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        macro_precision=sum(m.precision for m in por_clase) / conteo,
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        macro_sensibilidad=sum(m.recall for m in por_clase) / conteo,
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        macro_especificidad=sum(m.especificidad for m in por_clase) / conteo,
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        macro_f1=sum(m.f1 for m in por_clase) / conteo,
        # Asigna o actualiza el valor de total.
        total=total,
    # Ejecuta una llamada a función o método.
    )
