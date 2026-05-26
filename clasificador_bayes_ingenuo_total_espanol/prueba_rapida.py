"""Prueba rápida sin abrir la interfaz.

Sirve para comprobar que el núcleo del programa entrena, predice y calcula
matriz de confusión sin usar sklearn.
"""

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.aplicacion.servicio_clasificador import ServicioClasificador

# Asigna o actualiza el valor de service.
service = ServicioClasificador()

# Asigna o actualiza el valor de resultado.
resultado = service.ejecutar_validacion_mismo_dataset(
    # Asigna o actualiza el valor de ruta_dataset.
    ruta_dataset="datos/clientes_sushi_demo.csv",
    # Asigna o actualiza el valor de columna_clase.
    columna_clase="Interes",
    # Asigna o actualiza el valor de porcentaje_entrenamiento.
    porcentaje_entrenamiento=70,
    # Asigna o actualiza el valor de metodo_continuas.
    metodo_continuas="gaussiana",
    # Asigna o actualiza el valor de intervalos.
    intervalos=4,
    # Guarda o utiliza el valor alpha del suavizado de Laplace.
    alpha=1.0,
    # Asigna o actualiza el valor de seed.
    seed=76,
# Ejecuta una llamada a función o método.
)

# Asigna o actualiza el valor de metricas.
metricas = resultado.metricas

# Construye o muestra la matriz de confusión.
print("MATRIZ DE CONFUSIÓN")
# Asigna un valor o parámetro necesario para el proceso.
print("Filas = clase real | Columnas = clase predicha")
# Ejecuta una llamada a función o método.
print("Clases:", metricas.etiquetas)
# Recorre una colección elemento por elemento.
for etiqueta, fila in zip(metricas.etiquetas, metricas.matriz):
    # Ejecuta una llamada a función o método.
    print(etiqueta, fila)

# Ejecuta una llamada a función o método.
print("\nMÉTRICAS")
# Calcula o muestra una métrica de evaluación del modelo.
print("Accuracy:", round(metricas.exactitud, 4))
# Recorre una colección elemento por elemento.
for m in metricas.por_clase:
    # Línea de código necesaria para completar el flujo del programa.
    print(
        # Línea de código necesaria para completar el flujo del programa.
        m.etiqueta,
        # Calcula o muestra una métrica de evaluación del modelo.
        "precision=", round(m.precision, 4),
        # Calcula o muestra una métrica de evaluación del modelo.
        "recall=", round(m.recall, 4),
        # Calcula o muestra una métrica de evaluación del modelo.
        "especificidad=", round(m.especificidad, 4),
        # Calcula o muestra una métrica de evaluación del modelo.
        "f1=", round(m.f1, 4),
        # Asigna un valor o parámetro necesario para el proceso.
        "soporte=", m.soporte,
    # Ejecuta una llamada a función o método.
    )
