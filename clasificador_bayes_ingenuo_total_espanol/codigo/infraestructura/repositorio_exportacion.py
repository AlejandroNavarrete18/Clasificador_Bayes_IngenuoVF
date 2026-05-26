# Activa compatibilidad moderna de anotaciones de tipos en Python.
from __future__ import annotations

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from pathlib import Path
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from typing import Dict, List

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.dominio.metricas import ResultadoMetricas


# Define la función o método exportar_reporte_texto.
def exportar_reporte_texto(
    # Línea de código necesaria para completar el flujo del programa.
    ruta: str,
    # Línea de código necesaria para completar el flujo del programa.
    title: str,
    # Línea de código necesaria para completar el flujo del programa.
    configuration: Dict[str, str],
    # Línea de código necesaria para completar el flujo del programa.
    lineas_manuales: List[str],
    # Línea de código necesaria para completar el flujo del programa.
    metricas: ResultadoMetricas | None,
    # Línea de código necesaria para completar el flujo del programa.
    prediction_rows: List[Dict[str, str]],
# Línea de código necesaria para completar el flujo del programa.
) -> None:
    # Asigna o actualiza el valor de file_path.
    file_path = Path(ruta)
    # Asigna o actualiza el valor de file_path.parent.mkdir(parents.
    file_path.parent.mkdir(parents=True, exist_ok=True)
    # Abre un recurso de forma segura y lo cierra automáticamente al terminar.
    with file_path.open("w", encoding="utf-8") as f:
        # Ejecuta una llamada a función o método.
        f.write(title + "\n")
        # Obtiene la cantidad de elementos para validar o calcular.
        f.write("=" * len(title) + "\n\n")
        # Ejecuta una llamada a función o método.
        f.write("CONFIGURACIÓN\n")
        # Recorre una colección elemento por elemento.
        for key, value in configuration.items():
            # Ejecuta una llamada a función o método.
            f.write(f"- {key}: {value}\n")
        # Ejecuta una llamada a función o método.
        f.write("\nCÁLCULOS MANUALES DEL MODELO\n")
        # Une varios textos en una sola cadena.
        f.write("\n".join(lineas_manuales))
        # Ejecuta una llamada a función o método.
        f.write("\n\n")
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if metricas is not None:
            # Construye o muestra la matriz de confusión.
            f.write("MATRIZ DE CONFUSIÓN\n")
            # Asigna un valor o parámetro necesario para el proceso.
            f.write("Nota: filas = clase real, columnas = clase predicha.\n")
            # Une varios textos en una sola cadena.
            f.write("Real\\Pred," + ",".join(metricas.etiquetas) + ",Total real\n")
            # Obtiene la cantidad de elementos para validar o calcular.
            column_totals = [sum(metricas.matriz[row][col] for row in range(len(metricas.etiquetas))) for col in range(len(metricas.etiquetas))]
            # Recorre una colección elemento por elemento.
            for etiqueta, row in zip(metricas.etiquetas, metricas.matriz):
                # Une varios textos en una sola cadena.
                f.write(etiqueta + "," + ",".join(str(x) for x in row) + f",{sum(row)}\n")
            # Une varios textos en una sola cadena.
            f.write("Total predicho," + ",".join(str(x) for x in column_totals) + f",{metricas.total}\n")
            # Ejecuta una llamada a función o método.
            f.write("\nDESGLOSE TP/FP/FN/TN POR CLASE\n")
            # Ejecuta una llamada a función o método.
            f.write("Clase,TP,FP,FN,TN\n")
            # Recorre una colección elemento por elemento.
            for i, etiqueta in enumerate(metricas.etiquetas):
                # Construye o muestra la matriz de confusión.
                tp = metricas.matriz[i][i]
                # Obtiene la cantidad de elementos para validar o calcular.
                fn = sum(metricas.matriz[i][j] for j in range(len(metricas.etiquetas)) if j != i)
                # Obtiene la cantidad de elementos para validar o calcular.
                fp = sum(metricas.matriz[j][i] for j in range(len(metricas.etiquetas)) if j != i)
                # Asigna o actualiza el valor de tn.
                tn = metricas.total - tp - fn - fp
                # Ejecuta una llamada a función o método.
                f.write(f"{etiqueta},{tp},{fp},{fn},{tn}\n")
            # Ejecuta una llamada a función o método.
            f.write("\nMÉTRICAS POR CLASE\n")
            # Calcula o muestra una métrica de evaluación del modelo.
            f.write("Clase,Precisión,Recall,Especificidad,F1,Soporte\n")
            # Recorre una colección elemento por elemento.
            for m in metricas.por_clase:
                # Calcula o muestra una métrica de evaluación del modelo.
                f.write(f"{m.etiqueta},{m.precision:.6f},{m.recall:.6f},{m.especificidad:.6f},{m.f1:.6f},{m.soporte}\n")
            # Ejecuta una llamada a función o método.
            f.write("\n")
            # Calcula o muestra una métrica de evaluación del modelo.
            f.write(f"Accuracy: {metricas.exactitud:.6f}\n")
            # Calcula o muestra una métrica de evaluación del modelo.
            f.write(f"Macro precisión: {metricas.macro_precision:.6f}\n")
            # Calcula o muestra una métrica de evaluación del modelo.
            f.write(f"Macro recall: {metricas.macro_sensibilidad:.6f}\n")
            # Calcula o muestra una métrica de evaluación del modelo.
            f.write(f"Macro especificidad: {metricas.macro_especificidad:.6f}\n")
            # Calcula o muestra una métrica de evaluación del modelo.
            f.write(f"Macro F1: {metricas.macro_f1:.6f}\n")
            # Ejecuta una llamada a función o método.
            f.write("\n")
        # Ejecuta una llamada a función o método.
        f.write("PREDICCIONES\n")
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if prediction_rows:
            # Asigna o actualiza el valor de encabezados.
            encabezados = list(prediction_rows[0].keys())
            # Une varios textos en una sola cadena.
            f.write(",".join(encabezados) + "\n")
            # Recorre una colección elemento por elemento.
            for row in prediction_rows:
                # Une varios textos en una sola cadena.
                f.write(",".join(str(row.get(h, "")) for h in encabezados) + "\n")
