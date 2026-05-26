# Activa compatibilidad moderna de anotaciones de tipos en Python.
from __future__ import annotations

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from dataclasses import dataclass
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from typing import List


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase Intervalo, que agrupa datos o comportamientos relacionados.
class Intervalo:
    # Línea de código necesaria para completar el flujo del programa.
    indice: int
    # Línea de código necesaria para completar el flujo del programa.
    limite_inferior: float
    # Línea de código necesaria para completar el flujo del programa.
    limite_superior: float
    # Asigna un valor o parámetro necesario para el proceso.
    incluir_superior: bool = False

    # Define la función o método etiqueta.
    def etiqueta(self) -> str:
        # Asigna o actualiza el valor de derecha.
        derecha = "]" if self.incluir_superior else ")"
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return f"I{self.indice + 1}: [{self.limite_inferior:.6g}, {self.limite_superior:.6g}{derecha}"

    # Define la función o método contiene.
    def contiene(self, value: float) -> bool:
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if self.incluir_superior:
            # Devuelve el resultado calculado al lugar donde se llamó la función.
            return self.limite_inferior <= value <= self.limite_superior
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return self.limite_inferior <= value < self.limite_superior


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase ModeloDiscretizacion, que agrupa datos o comportamientos relacionados.
class ModeloDiscretizacion:
    # Línea de código necesaria para completar el flujo del programa.
    metodo: str
    # Línea de código necesaria para completar el flujo del programa.
    intervalos: List[Intervalo]

    # Define la función o método ubicar.
    def ubicar(self, value: float) -> str:
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if not self.intervalos:
            # Devuelve el resultado calculado al lugar donde se llamó la función.
            return "SIN_INTERVALO"
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if value < self.intervalos[0].limite_inferior:
            # Devuelve el resultado calculado al lugar donde se llamó la función.
            return "MENOR_AL_MINIMO"
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if value > self.intervalos[-1].limite_superior:
            # Devuelve el resultado calculado al lugar donde se llamó la función.
            return "MAYOR_AL_MAXIMO"
        # Recorre una colección elemento por elemento.
        for b in self.intervalos:
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if b.contiene(value):
                # Devuelve el resultado calculado al lugar donde se llamó la función.
                return b.etiqueta()
        # Por redondeos, si coincide con el último límite superior.
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return self.intervalos[-1].etiqueta()

    # Define la función o método etiquetas.
    def etiquetas(self) -> List[str]:
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return [b.etiqueta() for b in self.intervalos]


# Define la función o método crear_intervalos_ancho_igual.
def crear_intervalos_ancho_igual(valores: List[float], cantidad_intervalos: int) -> ModeloDiscretizacion:
    # Asigna o actualiza el valor de minimo.
    minimo = min(valores)
    # Asigna o actualiza el valor de maximo.
    maximo = max(valores)
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if minimo == maximo:
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return ModeloDiscretizacion("ancho_igual", [Intervalo(0, minimo - 0.5, maximo + 0.5, True)])
    # Asigna o actualiza el valor de ancho.
    ancho = (maximo - minimo) / cantidad_intervalos
    # Asigna un valor o parámetro necesario para el proceso.
    intervalos: List[Intervalo] = []
    # Recorre una colección elemento por elemento.
    for i in range(cantidad_intervalos):
        # Asigna o actualiza el valor de limite_inferior.
        limite_inferior = minimo + i * ancho
        # Asigna o actualiza el valor de limite_superior.
        limite_superior = minimo + (i + 1) * ancho if i < cantidad_intervalos - 1 else maximo
        # Agrega un nuevo elemento a una lista.
        intervalos.append(Intervalo(i, limite_inferior, limite_superior, incluir_superior=(i == cantidad_intervalos - 1)))
    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return ModeloDiscretizacion("ancho_igual", intervalos)


# Define la función o método crear_intervalos_frecuencia_igual.
def crear_intervalos_frecuencia_igual(valores: List[float], cantidad_intervalos: int) -> ModeloDiscretizacion:
    # Ordena valores para mostrar resultados de forma consistente.
    valores_ordenados = sorted(valores)
    # Obtiene la cantidad de elementos para validar o calcular.
    n = len(valores_ordenados)
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if n == 0:
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return ModeloDiscretizacion("frecuencia_igual", [])
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if valores_ordenados[0] == valores_ordenados[-1]:
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return ModeloDiscretizacion("frecuencia_igual", [Intervalo(0, valores_ordenados[0] - 0.5, valores_ordenados[-1] + 0.5, True)])

    # Asigna o actualiza el valor de intervalos_reales.
    intervalos_reales = min(cantidad_intervalos, n)
    # Asigna o actualiza el valor de limites.
    limites = [valores_ordenados[0]]
    # Recorre una colección elemento por elemento.
    for i in range(1, intervalos_reales):
        # corte por cuantiles manuales
        # Asigna o actualiza el valor de pos.
        pos = int(round(i * n / intervalos_reales))
        # Asigna o actualiza el valor de pos.
        pos = max(1, min(pos, n - 1))
        # Agrega un nuevo elemento a una lista.
        limites.append(valores_ordenados[pos])
    # Agrega un nuevo elemento a una lista.
    limites.append(valores_ordenados[-1])

    # Evita límites repetidos por valores duplicados.
    # Asigna o actualiza el valor de limites_unicos.
    limites_unicos = [limites[0]]
    # Recorre una colección elemento por elemento.
    for value in limites[1:]:
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if value > limites_unicos[-1]:
            # Agrega un nuevo elemento a una lista.
            limites_unicos.append(value)
    # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
    if len(limites_unicos) == 1:
        # Agrega un nuevo elemento a una lista.
        limites_unicos.append(limites_unicos[0] + 1.0)

    # Asigna un valor o parámetro necesario para el proceso.
    intervalos: List[Intervalo] = []
    # Recorre una colección elemento por elemento.
    for i in range(len(limites_unicos) - 1):
        # Agrega un nuevo elemento a una lista.
        intervalos.append(
            # Línea de código necesaria para completar el flujo del programa.
            Intervalo(
                # Línea de código necesaria para completar el flujo del programa.
                i,
                # Línea de código necesaria para completar el flujo del programa.
                limites_unicos[i],
                # Línea de código necesaria para completar el flujo del programa.
                limites_unicos[i + 1],
                # Obtiene la cantidad de elementos para validar o calcular.
                incluir_superior=(i == len(limites_unicos) - 2),
            # Ejecuta una llamada a función o método.
            )
        # Ejecuta una llamada a función o método.
        )
    # Devuelve el resultado calculado al lugar donde se llamó la función.
    return ModeloDiscretizacion("frecuencia_igual", intervalos)
