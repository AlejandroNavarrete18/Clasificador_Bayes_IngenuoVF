# Activa compatibilidad moderna de anotaciones de tipos en Python.
from __future__ import annotations

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from dataclasses import dataclass
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from typing import Dict, List, Optional

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.dominio.division_datos import division_simple_estratificada
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.dominio.metricas import ResultadoMetricas, calcular_metricas
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.dominio.bayes_ingenuo import BayesIngenuoManual, ResultadoPrediccion
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.dominio.validadores import InformacionDataset, validar_dataset, validar_registros_externos, validar_parametros
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.infraestructura.repositorio_csv import leer_csv


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase ResultadoEvaluacion, que agrupa datos o comportamientos relacionados.
class ResultadoEvaluacion:
    # Línea de código necesaria para completar el flujo del programa.
    modo: str
    # Línea de código necesaria para completar el flujo del programa.
    informacion_dataset: InformacionDataset
    # Línea de código necesaria para completar el flujo del programa.
    train_rows: List[Dict[str, str]]
    # Línea de código necesaria para completar el flujo del programa.
    test_rows: List[Dict[str, str]]
    # Línea de código necesaria para completar el flujo del programa.
    predicciones: List[ResultadoPrediccion]
    # Línea de código necesaria para completar el flujo del programa.
    prediction_table: List[Dict[str, str]]
    # Línea de código necesaria para completar el flujo del programa.
    metricas: Optional[ResultadoMetricas]
    # Usa el clasificador Bayes Ingenuo manual implementado en la capa de dominio.
    modelo: BayesIngenuoManual
    # Línea de código necesaria para completar el flujo del programa.
    configuration: Dict[str, str]


# Declara la clase ServicioClasificador, que agrupa datos o comportamientos relacionados.
class ServicioClasificador:
    """Capa de aplicación: coordina validación, entrenamiento, predicción y métricas."""

    # Define la función o método ejecutar_validacion_mismo_dataset.
    def ejecutar_validacion_mismo_dataset(
        # Línea de código necesaria para completar el flujo del programa.
        self,
        # Línea de código necesaria para completar el flujo del programa.
        ruta_dataset: str,
        # Línea de código necesaria para completar el flujo del programa.
        columna_clase: str,
        # Línea de código necesaria para completar el flujo del programa.
        porcentaje_entrenamiento: int,
        # Línea de código necesaria para completar el flujo del programa.
        metodo_continuas: str,
        # Línea de código necesaria para completar el flujo del programa.
        intervalos: int,
        # Línea de código necesaria para completar el flujo del programa.
        alpha: float,
        # Línea de código necesaria para completar el flujo del programa.
        seed: int,
    # Línea de código necesaria para completar el flujo del programa.
    ) -> ResultadoEvaluacion:
        # Ejecuta una llamada a función o método.
        validar_parametros(porcentaje_entrenamiento, intervalos, alpha, seed)
        # Lee un archivo CSV desde la capa de infraestructura.
        encabezados, registros = leer_csv(ruta_dataset)
        # Asigna o actualiza el valor de info.
        info = validar_dataset(registros, encabezados, columna_clase)
        # Asigna un valor o parámetro necesario para el proceso.
        train_rows, test_rows = division_simple_estratificada(registros, columna_clase, porcentaje_entrenamiento, seed)
        # Usa el clasificador Bayes Ingenuo manual implementado en la capa de dominio.
        modelo = BayesIngenuoManual(metodo_continuas, intervalos, alpha)
        # Ejecuta una llamada a función o método.
        modelo.fit(info, train_rows)
        # Asigna o actualiza el valor de predicciones.
        predicciones = modelo.predecir_varios(test_rows)
        # Asigna o actualiza el valor de clases_reales.
        clases_reales = [str(row[columna_clase]).strip() for row in test_rows]
        # Asigna o actualiza el valor de clases_predichas.
        clases_predichas = [p.clase_predicha for p in predicciones]
        # Usa las métricas calculadas manualmente, sin sklearn.
        metricas = calcular_metricas(clases_reales, clases_predichas, info.etiquetas_clase)
        # Asigna o actualiza el valor de prediction_table.
        prediction_table = self._construir_tabla_predicciones(info, test_rows, predicciones, include_real=True)
        # Asigna o actualiza el valor de configuration.
        configuration = {
            # Línea de código necesaria para completar el flujo del programa.
            "Modo": "Mismo dataset con validación simple",
            # Línea de código necesaria para completar el flujo del programa.
            "Dataset": ruta_dataset,
            # Línea de código necesaria para completar el flujo del programa.
            "Clase": columna_clase,
            # Línea de código necesaria para completar el flujo del programa.
            "Entrenamiento": f"{porcentaje_entrenamiento}%",
            # Línea de código necesaria para completar el flujo del programa.
            "Prueba": f"{100 - porcentaje_entrenamiento}%",
            # Línea de código necesaria para completar el flujo del programa.
            "Método continuas": metodo_continuas,
            # Línea de código necesaria para completar el flujo del programa.
            "Intervalos": str(intervalos),
            # Línea de código necesaria para completar el flujo del programa.
            "Alpha Laplace": str(alpha),
            # Línea de código necesaria para completar el flujo del programa.
            "Semilla": str(seed),
            # Obtiene la cantidad de elementos para validar o calcular.
            "Filas entrenamiento": str(len(train_rows)),
            # Obtiene la cantidad de elementos para validar o calcular.
            "Filas prueba": str(len(test_rows)),
        # Línea de código necesaria para completar el flujo del programa.
        }
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return ResultadoEvaluacion("same_dataset", info, train_rows, test_rows, predicciones, prediction_table, metricas, modelo, configuration)

    # Define la función o método ejecutar_prediccion_archivo_externo.
    def ejecutar_prediccion_archivo_externo(
        # Línea de código necesaria para completar el flujo del programa.
        self,
        # Línea de código necesaria para completar el flujo del programa.
        ruta_dataset: str,
        # Línea de código necesaria para completar el flujo del programa.
        ruta_externa: str,
        # Línea de código necesaria para completar el flujo del programa.
        columna_clase: str,
        # Línea de código necesaria para completar el flujo del programa.
        metodo_continuas: str,
        # Línea de código necesaria para completar el flujo del programa.
        intervalos: int,
        # Línea de código necesaria para completar el flujo del programa.
        alpha: float,
    # Línea de código necesaria para completar el flujo del programa.
    ) -> ResultadoEvaluacion:
        # Ejecuta una llamada a función o método.
        validar_parametros(70, intervalos, alpha, 76)
        # Lee un archivo CSV desde la capa de infraestructura.
        encabezados, registros = leer_csv(ruta_dataset)
        # Asigna o actualiza el valor de info.
        info = validar_dataset(registros, encabezados, columna_clase)
        # Lee un archivo CSV desde la capa de infraestructura.
        ext_headers, ext_rows = leer_csv(ruta_externa)
        # Asigna un valor o parámetro necesario para el proceso.
        tiene_clase, _ = validar_registros_externos(ext_rows, ext_headers, info.columnas_atributos, columna_clase)
        # Usa el clasificador Bayes Ingenuo manual implementado en la capa de dominio.
        modelo = BayesIngenuoManual(metodo_continuas, intervalos, alpha)
        # Ejecuta una llamada a función o método.
        modelo.fit(info, registros)
        # Asigna o actualiza el valor de predicciones.
        predicciones = modelo.predecir_varios(ext_rows)
        # Asigna un valor o parámetro necesario para el proceso.
        metricas: ResultadoMetricas | None = None
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if tiene_clase:
            # Asigna o actualiza el valor de clases_reales.
            clases_reales = [str(row[columna_clase]).strip() for row in ext_rows]
            # Asigna o actualiza el valor de clases_predichas.
            clases_predichas = [p.clase_predicha for p in predicciones]
            # Usa las métricas calculadas manualmente, sin sklearn.
            metricas = calcular_metricas(clases_reales, clases_predichas, info.etiquetas_clase)
        # Asigna o actualiza el valor de prediction_table.
        prediction_table = self._construir_tabla_predicciones(info, ext_rows, predicciones, include_real=tiene_clase)
        # Asigna o actualiza el valor de configuration.
        configuration = {
            # Línea de código necesaria para completar el flujo del programa.
            "Modo": "Archivo externo de prueba",
            # Línea de código necesaria para completar el flujo del programa.
            "Dataset entrenamiento": ruta_dataset,
            # Línea de código necesaria para completar el flujo del programa.
            "Archivo externo": ruta_externa,
            # Línea de código necesaria para completar el flujo del programa.
            "Clase": columna_clase,
            # Línea de código necesaria para completar el flujo del programa.
            "Método continuas": metodo_continuas,
            # Línea de código necesaria para completar el flujo del programa.
            "Intervalos": str(intervalos),
            # Línea de código necesaria para completar el flujo del programa.
            "Alpha Laplace": str(alpha),
            # Obtiene la cantidad de elementos para validar o calcular.
            "Filas entrenamiento": str(len(registros)),
            # Obtiene la cantidad de elementos para validar o calcular.
            "Filas externas": str(len(ext_rows)),
            # Línea de código necesaria para completar el flujo del programa.
            "Archivo externo tiene clase real": "Sí" if tiene_clase else "No",
        # Línea de código necesaria para completar el flujo del programa.
        }
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return ResultadoEvaluacion("external", info, registros, ext_rows, predicciones, prediction_table, metricas, modelo, configuration)

    # Define la función o método _construir_tabla_predicciones.
    def _construir_tabla_predicciones(
        # Línea de código necesaria para completar el flujo del programa.
        self,
        # Línea de código necesaria para completar el flujo del programa.
        info: InformacionDataset,
        # Línea de código necesaria para completar el flujo del programa.
        registros: List[Dict[str, str]],
        # Línea de código necesaria para completar el flujo del programa.
        predicciones: List[ResultadoPrediccion],
        # Línea de código necesaria para completar el flujo del programa.
        include_real: bool,
    # Línea de código necesaria para completar el flujo del programa.
    ) -> List[Dict[str, str]]:
        # Asigna un valor o parámetro necesario para el proceso.
        table: List[Dict[str, str]] = []
        # Recorre una colección elemento por elemento.
        for indice, (row, pred) in enumerate(zip(registros, predicciones), start=1):
            # Asigna un valor o parámetro necesario para el proceso.
            out: Dict[str, str] = {"#": str(indice)}
            # Recorre una colección elemento por elemento.
            for col in info.columnas_atributos:
                # Asigna o actualiza el valor de out[col].
                out[col] = str(row.get(col, ""))
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if include_real:
                # Asigna un valor o parámetro necesario para el proceso.
                out["Clase real"] = str(row.get(info.columna_clase, ""))
            # Asigna un valor o parámetro necesario para el proceso.
            out["Clase predicha"] = pred.clase_predicha
            # Recorre una colección elemento por elemento.
            for etiqueta in info.etiquetas_clase:
                # Calcula o almacena probabilidades usadas por el clasificador.
                out[f"P({etiqueta})"] = f"{pred.probabilidades.get(etiqueta, 0):.6f}"
            # Agrega un nuevo elemento a una lista.
            table.append(out)
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return table
