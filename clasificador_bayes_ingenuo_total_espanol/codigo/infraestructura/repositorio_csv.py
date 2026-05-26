# Activa compatibilidad moderna de anotaciones de tipos en Python.
from __future__ import annotations

# Importa un módulo necesario para que este archivo pueda trabajar.
import csv
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from pathlib import Path
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from typing import Dict, List, Tuple

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.dominio.validadores import ErrorValidacion


# Define la función o método leer_csv.
def leer_csv(ruta: str) -> Tuple[List[str], List[Dict[str, str]]]:
    # Asigna o actualiza el valor de file_path.
    file_path = Path(ruta)
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not file_path.exists():
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion(f"No se encontró el archivo: {ruta}")
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if file_path.suffix.lower() != ".csv":
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El archivo debe tener extensión .csv")

    # Inicia un bloque protegido para capturar errores controladamente.
    try:
        # Asigna o actualiza el valor de raw.
        raw = file_path.read_text(encoding="utf-8-sig")
    # Captura un error específico para mostrar un mensaje o aplicar una solución.
    except UnicodeDecodeError:
        # Asigna o actualiza el valor de raw.
        raw = file_path.read_text(encoding="latin-1")

    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not raw.strip():
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El archivo CSV está vacío.")

    # Inicia un bloque protegido para capturar errores controladamente.
    try:
        # Asigna o actualiza el valor de dialect.
        dialect = csv.Sniffer().sniff(raw[:4096], delimiters=",;\t|")
    # Captura un error específico para mostrar un mensaje o aplicar una solución.
    except csv.Error:
        # Asigna o actualiza el valor de dialect.
        dialect = csv.excel

    # Asigna un valor o parámetro necesario para el proceso.
    registros: List[Dict[str, str]] = []
    # Asigna o actualiza el valor de reader.
    reader = csv.DictReader(raw.splitlines(), dialect=dialect)
    # Asigna o actualiza el valor de encabezados.
    encabezados = reader.fieldnames or []
    # Asigna o actualiza el valor de encabezados.
    encabezados = [str(h).strip() for h in encabezados]
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not encabezados:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El CSV no tiene encabezados válidos.")
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if len(set(encabezados)) != len(encabezados):
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El CSV tiene columnas repetidas en el encabezado.")

    # Recorre una colección elemento por elemento.
    for row in reader:
        # Asigna o actualiza el valor de clean_row.
        clean_row = {h: str(row.get(h, "")).strip() for h in encabezados}
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if any(value != "" for value in clean_row.values()):
            # Agrega un nuevo elemento a una lista.
            registros.append(clean_row)

    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if not registros:
        # Detiene el proceso y lanza un error controlado con un mensaje claro.
        raise ErrorValidacion("El CSV no contiene filas de datos.")
    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return encabezados, registros


# Define la función o método escribir_csv.
def escribir_csv(ruta: str, encabezados: List[str], registros: List[Dict[str, str]]) -> None:
    # Asigna o actualiza el valor de file_path.
    file_path = Path(ruta)
    # Asigna o actualiza el valor de file_path.parent.mkdir(parents.
    file_path.parent.mkdir(parents=True, exist_ok=True)
    # Abre un recurso de forma segura y lo cierra automáticamente al terminar.
    with file_path.open("w", encoding="utf-8-sig", newline="") as f:
        # Asigna o actualiza el valor de writer.
        writer = csv.DictWriter(f, fieldnames=encabezados)
        # Ejecuta una llamada a función o método.
        writer.writeheader()
        # Recorre una colección elemento por elemento.
        for row in registros:
            # Ejecuta una llamada a función o método.
            writer.writerow({h: row.get(h, "") for h in encabezados})
