# Clasificador Bayes Ingenuo Manual

Aplicación de escritorio desarrollada en **Python** para clasificar instancias con el método **Bayes Ingenuo**. El proyecto está organizado por capas, con carpetas y documentación en español.

## Punto importante sobre el desarrollo manual

No se utiliza `sklearn` para entrenar, clasificar, dividir datos o calcular métricas.

Las partes hechas manualmente son las que sí lo requieren para demostrar el funcionamiento del algoritmo:

- Probabilidades a priori `P(clase)`.
- Probabilidades condicionales `P(valor | clase)`.
- Suavizado de Laplace para variables discretas.
- Media, varianza y función de densidad normal para variables continuas.
- Discretización de continuas por intervalos de ancho igual.
- Discretización de continuas por intervalos de frecuencia igual.
- Predicción de cada instancia usando Bayes Ingenuo.
- Matriz de confusión.
- Precisión, recall/exhaustividad, especificidad, F1 y exactitud.
- División simple configurable entrenamiento/prueba.

Para partes que no forman parte directa del algoritmo, se usan herramientas normales de Python:

- `tkinter` para la interfaz gráfica.
- `csv`, `math`, `random`, `dataclasses`, `pathlib` y módulos estándar de Python.

## Estructura del proyecto

```text
clasificador_bayes_ingenuo_espanol/
├── main.py
├── prueba_rapida.py
├── README.md
├── requirements.txt
├── .gitignore
├── datos/
│   ├── clientes_sushi_demo.csv
│   ├── clientes_sushi_prueba_externa_con_clase.csv
│   └── clientes_sushi_prueba_externa_sin_clase.csv
├── documentacion/
│   ├── CHECKLIST_CUMPLIMIENTO.md
│   ├── DOCUMENTACION_PROYECTO.md
│   └── MANUAL_USUARIO.md
└── codigo/
    ├── dominio/
    │   ├── bayes_ingenuo.py
    │   ├── metricas.py
    │   ├── discretizacion.py
    │   ├── division_datos.py
    │   └── validadores.py
    ├── aplicacion/
    │   └── servicio_clasificador.py
    ├── infraestructura/
    │   ├── repositorio_csv.py
    │   └── repositorio_exportacion.py
    └── presentacion/
        └── ventana_principal.py
```

## Capas del proyecto

### 1. Capa de presentación

Ubicación: `codigo/presentacion/ventana_principal.py`

Contiene la interfaz gráfica. Permite cargar dataset, elegir columna de clase, seleccionar validación simple o archivo externo, configurar el método de variables continuas y revisar resultados.

### 2. Capa de aplicación

Ubicación: `codigo/aplicacion/servicio_clasificador.py`

Coordina el flujo del sistema: validación, división de datos, entrenamiento, predicción y generación de métricas.

### 3. Capa de dominio

Ubicación: `codigo/dominio/`

Aquí están las operaciones principales del algoritmo:

- `bayes_ingenuo.py`: entrenamiento y predicción Bayes Ingenuo.
- `metricas.py`: matriz de confusión y métricas.
- `discretizacion.py`: intervalos de ancho igual y frecuencia igual.
- `division_datos.py`: validación simple entrenamiento/prueba.
- `validadores.py`: validaciones de dataset y parámetros.

### 4. Capa de infraestructura

Ubicación: `codigo/infraestructura/`

Se encarga de leer archivos CSV y exportar reportes TXT.

## Ejecución

Desde la carpeta del proyecto:

```bash
python main.py
```

En Windows también puedes usar:

```bash
py main.py
```

## Prueba rápida con interfaz

1. Ejecuta `python main.py`.
2. Carga el archivo `datos/clientes_sushi_demo.csv`.
3. Selecciona como atributo de clase `Interes`.
4. Usa validación simple con 70% de entrenamiento.
5. Selecciona método de continuas `gaussiana`.
6. Presiona **Analizar / Entrenar**.
7. Revisa primero la pestaña **Matriz de confusión**.

## Archivo externo

El archivo externo se usa para clasificar nuevas instancias. El modelo siempre se entrena con el dataset principal.

- Si el archivo externo tiene columna de clase real, el programa predice y calcula matriz de confusión y métricas.
- Si el archivo externo no tiene columna de clase real, el programa solo muestra predicciones, porque no existe una clase real para comparar.

## Notas finales

- El programa no es consola.
- No es Jupyter Notebook.
- No usa `sklearn`.
- La matriz de confusión está incluida en una pestaña principal.
- El dataset puede tener dos o más clases.
