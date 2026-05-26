# Activa compatibilidad moderna de anotaciones de tipos en Python.
from __future__ import annotations

# Importa un módulo necesario para que este archivo pueda trabajar.
import math
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from dataclasses import dataclass, field
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from typing import Dict, List, Tuple

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from .discretizacion import ModeloDiscretizacion, crear_intervalos_frecuencia_igual, crear_intervalos_ancho_igual
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from .validadores import InformacionDataset, ErrorValidacion, convertir_decimal


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase EstadisticasGaussianas, que agrupa datos o comportamientos relacionados.
class EstadisticasGaussianas:
    # Calcula o almacena estadísticas para variables continuas.
    media: float
    # Calcula o almacena estadísticas para variables continuas.
    varianza: float
    # Calcula o almacena estadísticas para variables continuas.
    desviacion: float
    # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
    conteo: int


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase EstadisticasDiscretas, que agrupa datos o comportamientos relacionados.
class EstadisticasDiscretas:
    # Línea de código necesaria para completar el flujo del programa.
    categorias: List[str]
    # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
    conteos_por_clase: Dict[str, Dict[str, int]]


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase EstadisticasDiscretizacionContinua, que agrupa datos o comportamientos relacionados.
class EstadisticasDiscretizacionContinua:
    # Trabaja con intervalos para discretizar variables continuas.
    modelo: ModeloDiscretizacion
    # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
    conteos_por_clase: Dict[str, Dict[str, int]]


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase ResultadoPrediccion, que agrupa datos o comportamientos relacionados.
class ResultadoPrediccion:
    # Línea de código necesaria para completar el flujo del programa.
    clase_predicha: str
    # Calcula o almacena probabilidades usadas por el clasificador.
    probabilidades: Dict[str, float]
    # Línea de código necesaria para completar el flujo del programa.
    puntajes_log: Dict[str, float]


# Convierte la siguiente clase en una estructura simple para guardar datos.
@dataclass
# Declara la clase ExplicacionManual, que agrupa datos o comportamientos relacionados.
class ExplicacionManual:
    # Calcula o almacena probabilidades usadas por el clasificador.
    probabilidades_clase: Dict[str, float] = field(default_factory=dict)
    # Asigna un valor o parámetro necesario para el proceso.
    gaussianas: Dict[str, Dict[str, EstadisticasGaussianas]] = field(default_factory=dict)
    # Asigna un valor o parámetro necesario para el proceso.
    discretas: Dict[str, EstadisticasDiscretas] = field(default_factory=dict)
    # Asigna un valor o parámetro necesario para el proceso.
    discretizadas: Dict[str, EstadisticasDiscretizacionContinua] = field(default_factory=dict)


# Declara la clase BayesIngenuoManual, que agrupa datos o comportamientos relacionados.
class BayesIngenuoManual:
    """Clasificador Bayes Ingenuo hecho con operaciones manuales.

    Fórmula base:
        P(C|X) proporcional a P(C) * P(x1|C) * P(x2|C) * ... * P(xn|C)

    No se utiliza sklearn. Las probabilidades, medias, varianzas, densidad normal,
    suavizado de Laplace, discretización y normalización se calculan paso a paso.
    """

    # Define la función o método __init__.
    def __init__(self, metodo_continuas: str = "gaussiana", intervalos: int = 4, alpha: float = 1.0):
        # Asigna o actualiza el valor de metodos_validos.
        metodos_validos = {"gaussiana", "ancho_igual", "frecuencia_igual"}
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if metodo_continuas not in metodos_validos:
            # Detiene el proceso y lanza un error controlado con un mensaje claro.
            raise ErrorValidacion("Método de continuas no válido.")
        # Asigna o actualiza el valor de self.metodo_continuas.
        self.metodo_continuas = metodo_continuas
        # Asigna o actualiza el valor de self.intervalos.
        self.intervalos = intervalos
        # Guarda o utiliza el valor alpha del suavizado de Laplace.
        self.alpha = alpha
        # Asigna un valor o parámetro necesario para el proceso.
        self.info: InformacionDataset | None = None
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        self.conteos_clase: Dict[str, int] = {}
        # Asigna un valor o parámetro necesario para el proceso.
        self.total_registros: int = 0
        # Asigna o actualiza el valor de self.explicacion.
        self.explicacion = ExplicacionManual()

    # Define la función o método fit.
    def fit(self, info: InformacionDataset, registros: List[Dict[str, str]]) -> None:
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if not registros:
            # Detiene el proceso y lanza un error controlado con un mensaje claro.
            raise ErrorValidacion("No hay registros de entrenamiento.")
        # Asigna o actualiza el valor de self.info.
        self.info = info
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        self.conteos_clase = {etiqueta: 0 for etiqueta in info.etiquetas_clase}
        # Recorre una colección elemento por elemento.
        for row in registros:
            # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
            self.conteos_clase[str(row[info.columna_clase]).strip()] += 1
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if any(conteo == 0 for conteo in self.conteos_clase.values()):
            # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
            missing = [etiqueta for etiqueta, conteo in self.conteos_clase.items() if conteo == 0]
            # Detiene el proceso y lanza un error controlado con un mensaje claro.
            raise ErrorValidacion("El entrenamiento no contiene registros de estas clases: " + ", ".join(missing))
        # Obtiene la cantidad de elementos para validar o calcular.
        self.total_registros = len(registros)
        # Asigna o actualiza el valor de self.explicacion.
        self.explicacion = ExplicacionManual()
        # Calcula o almacena probabilidades usadas por el clasificador.
        self._calcular_probabilidades_clase()
        # Calcula o almacena probabilidades usadas por el clasificador.
        self._calcular_probabilidades_atributos(registros)

    # Define la función o método _calcular_probabilidades_clase.
    def _calcular_probabilidades_clase(self) -> None:
        # Calcula o almacena probabilidades usadas por el clasificador.
        self.explicacion.probabilidades_clase = {}
        # Recorre una colección elemento por elemento.
        for etiqueta, conteo in self.conteos_clase.items():
            # Calcula o almacena probabilidades usadas por el clasificador.
            self.explicacion.probabilidades_clase[etiqueta] = conteo / self.total_registros

    # Define la función o método _calcular_probabilidades_atributos.
    def _calcular_probabilidades_atributos(self, registros: List[Dict[str, str]]) -> None:
        # Confirma una condición que debe cumplirse para continuar correctamente.
        assert self.info is not None
        # Recorre una colección elemento por elemento.
        for col in self.info.columnas_atributos:
            # Asigna o actualiza el valor de tipo_atributo.
            tipo_atributo = self.info.tipos_atributos[col]
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if tipo_atributo == "continua" and self.metodo_continuas == "gaussiana":
                # Asigna o actualiza el valor de self.explicacion.gaussianas[col].
                self.explicacion.gaussianas[col] = self._estadisticas_gaussianas(col, registros)
            # Evalúa una condición alternativa si la condición anterior no se cumplió.
            elif tipo_atributo == "continua":
                # Asigna o actualiza el valor de self.explicacion.discretizadas[col].
                self.explicacion.discretizadas[col] = self._estadisticas_discretizacion(col, registros)
            # Ejecuta este bloque cuando las condiciones anteriores no se cumplieron.
            else:
                # Asigna o actualiza el valor de self.explicacion.discretas[col].
                self.explicacion.discretas[col] = self._estadisticas_discretas(col, registros)

    # Define la función o método _registros_de_clase.
    def _registros_de_clase(self, registros: List[Dict[str, str]], etiqueta: str) -> List[Dict[str, str]]:
        # Confirma una condición que debe cumplirse para continuar correctamente.
        assert self.info is not None
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return [row for row in registros if str(row[self.info.columna_clase]).strip() == etiqueta]

    # Define la función o método _estadisticas_gaussianas.
    def _estadisticas_gaussianas(self, col: str, registros: List[Dict[str, str]]) -> Dict[str, EstadisticasGaussianas]:
        # Asigna un valor o parámetro necesario para el proceso.
        stats: Dict[str, EstadisticasGaussianas] = {}
        # Recorre una colección elemento por elemento.
        for etiqueta in self.conteos_clase:
            # Asigna o actualiza el valor de registros_clase.
            registros_clase = self._registros_de_clase(registros, etiqueta)
            # Convierte valores de texto a número decimal para operar variables continuas.
            valores = [convertir_decimal(row[col]) for row in registros_clase]
            # Obtiene la cantidad de elementos para validar o calcular.
            n = len(valores)
            # Calcula o almacena estadísticas para variables continuas.
            media = sum(valores) / n
            # Calcula o almacena estadísticas para variables continuas.
            varianza = sum((x - media) ** 2 for x in valores) / n
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if varianza == 0:
                # Calcula o almacena estadísticas para variables continuas.
                varianza = 1e-9
            # Calcula la raíz cuadrada necesaria para estadística o densidad normal.
            stats[etiqueta] = EstadisticasGaussianas(media=media, varianza=varianza, desviacion=math.sqrt(varianza), conteo=n)
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return stats

    # Define la función o método _estadisticas_discretas.
    def _estadisticas_discretas(self, col: str, registros: List[Dict[str, str]]) -> EstadisticasDiscretas:
        # Confirma una condición que debe cumplirse para continuar correctamente.
        assert self.info is not None
        # Ordena valores para mostrar resultados de forma consistente.
        categorias = sorted({str(row[col]).strip() for row in registros})
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        conteos_por_clase: Dict[str, Dict[str, int]] = {}
        # Recorre una colección elemento por elemento.
        for etiqueta in self.conteos_clase:
            # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
            conteos_por_clase[etiqueta] = {value: 0 for value in categorias}
            # Recorre una colección elemento por elemento.
            for row in self._registros_de_clase(registros, etiqueta):
                # Asigna o actualiza el valor de value.
                value = str(row[col]).strip()
                # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
                conteos_por_clase[etiqueta][value] += 1
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return EstadisticasDiscretas(categorias=categorias, conteos_por_clase=conteos_por_clase)

    # Define la función o método _estadisticas_discretizacion.
    def _estadisticas_discretizacion(self, col: str, registros: List[Dict[str, str]]) -> EstadisticasDiscretizacionContinua:
        # Convierte valores de texto a número decimal para operar variables continuas.
        valores = [convertir_decimal(row[col]) for row in registros]
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if self.metodo_continuas == "ancho_igual":
            # Trabaja con intervalos para discretizar variables continuas.
            modelo = crear_intervalos_ancho_igual(valores, self.intervalos)
        # Ejecuta este bloque cuando las condiciones anteriores no se cumplieron.
        else:
            # Trabaja con intervalos para discretizar variables continuas.
            modelo = crear_intervalos_frecuencia_igual(valores, self.intervalos)

        # Asigna o actualiza el valor de etiquetas.
        etiquetas = modelo.etiquetas()
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        conteos_por_clase: Dict[str, Dict[str, int]] = {}
        # Recorre una colección elemento por elemento.
        for etiqueta in self.conteos_clase:
            # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
            conteos_por_clase[etiqueta] = {etiqueta_intervalo: 0 for etiqueta_intervalo in etiquetas}
            # Recorre una colección elemento por elemento.
            for row in self._registros_de_clase(registros, etiqueta):
                # Convierte valores de texto a número decimal para operar variables continuas.
                etiqueta_intervalo = modelo.ubicar(convertir_decimal(row[col]))
                # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
                if etiqueta_intervalo not in conteos_por_clase[etiqueta]:
                    # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
                    conteos_por_clase[etiqueta][etiqueta_intervalo] = 0
                # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
                conteos_por_clase[etiqueta][etiqueta_intervalo] += 1
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return EstadisticasDiscretizacionContinua(modelo=modelo, conteos_por_clase=conteos_por_clase)

    # Define la función o método _densidad_gaussiana.
    def _densidad_gaussiana(self, x: float, stats: EstadisticasGaussianas) -> float:
        # f(x) = 1 / sqrt(2*pi*varianza) * e^(-(x-media)^2/(2*varianza))
        # Calcula la raíz cuadrada necesaria para estadística o densidad normal.
        denominador = math.sqrt(2 * math.pi * stats.varianza)
        # Calcula o almacena estadísticas para variables continuas.
        exponent = -((x - stats.media) ** 2) / (2 * stats.varianza)
        # Aplica la función exponencial como parte del cálculo probabilístico.
        probabilidad = (1 / denominador) * math.exp(exponent)
        # Evita log(0) por subdesbordamiento numérico.
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return max(probabilidad, 1e-300)

    # Define la función o método _probabilidad_discreta.
    def _probabilidad_discreta(self, col: str, value: str, class_label: str) -> float:
        # Asigna o actualiza el valor de stats.
        stats = self.explicacion.discretas[col]
        # Asigna o actualiza el valor de categorias_conocidas.
        categorias_conocidas = set(stats.categorias)
        # Obtiene la cantidad de elementos para validar o calcular.
        k = len(categorias_conocidas) + 1  # +1 para valores no vistos en entrenamiento
        # Asigna o actualiza el valor de valor_limpio.
        valor_limpio = str(value).strip()
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        conteo = stats.conteos_por_clase[class_label].get(valor_limpio, 0)
        # Guarda o utiliza el valor alpha del suavizado de Laplace.
        denominador = self.conteos_clase[class_label] + self.alpha * k
        # Guarda o utiliza el valor alpha del suavizado de Laplace.
        numerador = conteo + self.alpha
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return numerador / denominador

    # Define la función o método _probabilidad_discretizada.
    def _probabilidad_discretizada(self, col: str, value: float, class_label: str) -> float:
        # Asigna o actualiza el valor de stats.
        stats = self.explicacion.discretizadas[col]
        # Asigna o actualiza el valor de etiqueta_intervalo.
        etiqueta_intervalo = stats.modelo.ubicar(value)
        # Asigna o actualiza el valor de intervalos_conocidos.
        intervalos_conocidos = set(stats.modelo.etiquetas())
        # Obtiene la cantidad de elementos para validar o calcular.
        k = len(intervalos_conocidos) + 2  # +2 para menores/mayores al rango aprendido
        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
        conteo = stats.conteos_por_clase[class_label].get(etiqueta_intervalo, 0)
        # Guarda o utiliza el valor alpha del suavizado de Laplace.
        denominador = self.conteos_clase[class_label] + self.alpha * k
        # Guarda o utiliza el valor alpha del suavizado de Laplace.
        numerador = conteo + self.alpha
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return numerador / denominador

    # Define la función o método predecir_uno.
    def predecir_uno(self, row: Dict[str, str]) -> ResultadoPrediccion:
        # Confirma una condición que debe cumplirse para continuar correctamente.
        assert self.info is not None
        # Asigna un valor o parámetro necesario para el proceso.
        puntajes_log: Dict[str, float] = {}
        # Recorre una colección elemento por elemento.
        for etiqueta in self.info.etiquetas_clase:
            # Calcula o almacena probabilidades usadas por el clasificador.
            probabilidad_clase = self.explicacion.probabilidades_clase[etiqueta]
            # Usa logaritmos para sumar probabilidades pequeñas sin perder precisión numérica.
            puntaje_log = math.log(probabilidad_clase)
            # Recorre una colección elemento por elemento.
            for col in self.info.columnas_atributos:
                # Asigna o actualiza el valor de tipo_atributo.
                tipo_atributo = self.info.tipos_atributos[col]
                # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
                if tipo_atributo == "continua" and self.metodo_continuas == "gaussiana":
                    # Convierte valores de texto a número decimal para operar variables continuas.
                    value = convertir_decimal(row[col])
                    # Calcula o almacena probabilidades usadas por el clasificador.
                    probabilidad = self._densidad_gaussiana(value, self.explicacion.gaussianas[col][etiqueta])
                # Evalúa una condición alternativa si la condición anterior no se cumplió.
                elif tipo_atributo == "continua":
                    # Convierte valores de texto a número decimal para operar variables continuas.
                    value = convertir_decimal(row[col])
                    # Calcula o almacena probabilidades usadas por el clasificador.
                    probabilidad = self._probabilidad_discretizada(col, value, etiqueta)
                # Ejecuta este bloque cuando las condiciones anteriores no se cumplieron.
                else:
                    # Calcula o almacena probabilidades usadas por el clasificador.
                    probabilidad = self._probabilidad_discreta(col, str(row[col]), etiqueta)
                # Usa logaritmos para sumar probabilidades pequeñas sin perder precisión numérica.
                puntaje_log += math.log(probabilidad)
            # Asigna o actualiza el valor de puntajes_log[etiqueta].
            puntajes_log[etiqueta] = puntaje_log

        # Calcula o almacena probabilidades usadas por el clasificador.
        probabilidades = self._normalizar_puntajes_log(puntajes_log)
        # Calcula o almacena probabilidades usadas por el clasificador.
        clase_predicha = max(probabilidades, key=probabilidades.get)
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return ResultadoPrediccion(clase_predicha, probabilidades, puntajes_log)

    # Define la función o método predecir_varios.
    def predecir_varios(self, registros: List[Dict[str, str]]) -> List[ResultadoPrediccion]:
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return [self.predecir_uno(row) for row in registros]

    # Define la función o método _normalizar_puntajes_log.
    def _normalizar_puntajes_log(self, puntajes_log: Dict[str, float]) -> Dict[str, float]:
        # Asigna o actualiza el valor de maximo_log.
        maximo_log = max(puntajes_log.values())
        # Aplica la función exponencial como parte del cálculo probabilístico.
        puntajes_exp = {etiqueta: math.exp(value - maximo_log) for etiqueta, value in puntajes_log.items()}
        # Asigna o actualiza el valor de total.
        total = sum(puntajes_exp.values())
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return {etiqueta: value / total for etiqueta, value in puntajes_exp.items()}

    # Define la función o método lineas_resumen_manual.
    def lineas_resumen_manual(self) -> List[str]:
        """Resumen legible de los cálculos aprendidos para mostrar en interfaz."""
        # Asigna un valor o parámetro necesario para el proceso.
        lineas: List[str] = []
        # Agrega un nuevo elemento a una lista.
        lineas.append("PROBABILIDADES A PRIORI P(Clase)")
        # Recorre una colección elemento por elemento.
        for etiqueta, probabilidad_clase in self.explicacion.probabilidades_clase.items():
            # Agrega un nuevo elemento a una lista.
            lineas.append(f"  P({etiqueta}) = {self.conteos_clase[etiqueta]} / {self.total_registros} = {probabilidad_clase:.6f}")

        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if self.explicacion.gaussianas:
            # Agrega un nuevo elemento a una lista.
            lineas.append("\nVARIABLES CONTINUAS CON DISTRIBUCIÓN NORMAL")
            # Agrega un nuevo elemento a una lista.
            lineas.append("  Fórmula: f(x)=1/sqrt(2*pi*varianza) * exp(-((x-media)^2)/(2*varianza))")
            # Recorre una colección elemento por elemento.
            for col, por_clase in self.explicacion.gaussianas.items():
                # Agrega un nuevo elemento a una lista.
                lineas.append(f"  Atributo: {col}")
                # Recorre una colección elemento por elemento.
                for etiqueta, st in por_clase.items():
                    # Agrega un nuevo elemento a una lista.
                    lineas.append(
                        # Calcula o almacena estadísticas para variables continuas.
                        f"    Clase {etiqueta}: media={st.media:.6f}, varianza={st.varianza:.6f}, "
                        # Cuenta registros o frecuencias necesarias para Bayes Ingenuo.
                        f"desv.est={st.desviacion:.6f}, n={st.conteo}"
                    # Ejecuta una llamada a función o método.
                    )

        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if self.explicacion.discretizadas:
            # Asigna o actualiza el valor de method_name.
            method_name = "anchos iguales" if self.metodo_continuas == "ancho_igual" else "frecuencias iguales"
            # Agrega un nuevo elemento a una lista.
            lineas.append(f"\nVARIABLES CONTINUAS DISCRETIZADAS POR {method_name.upper()}")
            # Recorre una colección elemento por elemento.
            for col, stats in self.explicacion.discretizadas.items():
                # Agrega un nuevo elemento a una lista.
                lineas.append(f"  Atributo: {col}")
                # Recorre una colección elemento por elemento.
                for etiqueta_intervalo in stats.modelo.etiquetas():
                    # Agrega un nuevo elemento a una lista.
                    lineas.append(f"    {etiqueta_intervalo}")
                # Recorre una colección elemento por elemento.
                for etiqueta, counts in stats.conteos_por_clase.items():
                    # Une varios textos en una sola cadena.
                    joined = ", ".join(f"{k}={v}" for k, v in counts.items())
                    # Agrega un nuevo elemento a una lista.
                    lineas.append(f"    Conteos clase {etiqueta}: {joined}")

        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if self.explicacion.discretas:
            # Agrega un nuevo elemento a una lista.
            lineas.append("\nVARIABLES DISCRETAS CON SUAVIZADO DE LAPLACE")
            # Agrega un nuevo elemento a una lista.
            lineas.append("  Fórmula: P(valor|clase)=(conteo(valor,clase)+alpha)/(conteo(clase)+alpha*k)")
            # Recorre una colección elemento por elemento.
            for col, stats in self.explicacion.discretas.items():
                # Agrega un nuevo elemento a una lista.
                lineas.append(f"  Atributo: {col}; categorías={', '.join(stats.categorias)}")
                # Recorre una colección elemento por elemento.
                for etiqueta, counts in stats.conteos_por_clase.items():
                    # Une varios textos en una sola cadena.
                    joined = ", ".join(f"{k}={v}" for k, v in counts.items())
                    # Agrega un nuevo elemento a una lista.
                    lineas.append(f"    Conteos clase {etiqueta}: {joined}")
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return lineas
