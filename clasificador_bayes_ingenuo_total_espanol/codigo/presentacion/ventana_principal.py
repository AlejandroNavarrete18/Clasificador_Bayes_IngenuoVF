# Activa compatibilidad moderna de anotaciones de tipos en Python.
from __future__ import annotations

# Importa un módulo necesario para que este archivo pueda trabajar.
import os
# Importa un módulo necesario para que este archivo pueda trabajar.
import tkinter as tk
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from tkinter import filedialog, messagebox, ttk
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from typing import Dict, List, Optional

# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.aplicacion.servicio_clasificador import ServicioClasificador, ResultadoEvaluacion
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.dominio.metricas import ResultadoMetricas
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.dominio.validadores import ErrorValidacion, validar_dataset
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.infraestructura.repositorio_csv import leer_csv
# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.infraestructura.repositorio_exportacion import exportar_reporte_texto


# Declara la clase AplicacionBayes, que agrupa datos o comportamientos relacionados.
class AplicacionBayes(tk.Tk):
    """Interfaz gráfica de escritorio. No es consola ni Jupyter."""

    # Define la función o método __init__.
    def __init__(self) -> None:
        # Ejecuta una llamada a función o método.
        super().__init__()
        # Ejecuta una llamada a función o método.
        self.title("Clasificador Bayes Ingenuo Manual")
        # Ejecuta una llamada a función o método.
        self.geometry("1220x760")
        # Ejecuta una llamada a función o método.
        self.minsize(1100, 680)
        # Asigna o actualiza el valor de self.service.
        self.service = ServicioClasificador()
        # Asigna un valor o parámetro necesario para el proceso.
        self.last_result: Optional[ResultadoEvaluacion] = None
        # Asigna un valor o parámetro necesario para el proceso.
        self.dataset_headers: List[str] = []
        # Ejecuta una llamada a función o método.
        self._configurar_estilo()
        # Ejecuta una llamada a función o método.
        self._construir_interfaz()

    # Define la función o método _configurar_estilo.
    def _configurar_estilo(self) -> None:
        # Asigna o actualiza el valor de self.configure(bg.
        self.configure(bg="#f3f4f6")
        # Crea o configura un elemento de la interfaz gráfica.
        style = ttk.Style(self)
        # Inicia un bloque protegido para capturar errores controladamente.
        try:
            # Ejecuta una llamada a función o método.
            style.theme_use("clam")
        # Captura un error específico para mostrar un mensaje o aplicar una solución.
        except tk.TclError:
            # Línea de código necesaria para completar el flujo del programa.
            pass
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("TFrame", background="#f3f4f6")
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("Card.TFrame", background="#ffffff", relief="flat")
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("Title.TLabel", background="#f3f4f6", foreground="#111827", font=("Segoe UI", 21, "bold"))
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("Subtitle.TLabel", background="#f3f4f6", foreground="#4b5563", font=("Segoe UI", 10))
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("CardTitle.TLabel", background="#ffffff", foreground="#111827", font=("Segoe UI", 12, "bold"))
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("TLabel", background="#ffffff", foreground="#1f2937", font=("Segoe UI", 10))
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("Muted.TLabel", background="#ffffff", foreground="#6b7280", font=("Segoe UI", 9))
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=7)
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("Primary.TButton", background="#2563eb", foreground="white", font=("Segoe UI", 10, "bold"), padding=8)
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("Treeview", rowheight=27, font=("Segoe UI", 9))
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("TNotebook", background="#f3f4f6", borderwidth=0)
        # Asigna un valor o parámetro necesario para el proceso.
        style.configure("TNotebook.Tab", padding=(12, 7), font=("Segoe UI", 10))

    # Define la función o método _construir_interfaz.
    def _construir_interfaz(self) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        header = ttk.Frame(self, padding=(18, 14, 18, 8))
        # Coloca visualmente el elemento dentro de la ventana.
        header.pack(fill="x")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(header, text="Clasificador Bayes Ingenuo", style="Title.TLabel").pack(anchor="w")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(
            # Línea de código necesaria para completar el flujo del programa.
            header,
            # Calcula o almacena probabilidades usadas por el clasificador.
            text="Python de escritorio • sin sklearn • probabilidades, predicción y métricas calculadas manualmente",
            # Asigna o actualiza el valor de style.
            style="Subtitle.TLabel",
        # Coloca visualmente el elemento dentro de la ventana.
        ).pack(anchor="w", pady=(2, 0))

        # Crea o configura un elemento de la interfaz gráfica.
        root = ttk.Frame(self, padding=(18, 8, 18, 18))
        # Coloca visualmente el elemento dentro de la ventana.
        root.pack(fill="both", expand=True)
        # Asigna un valor o parámetro necesario para el proceso.
        root.columnconfigure(0, weight=0)
        # Asigna un valor o parámetro necesario para el proceso.
        root.columnconfigure(1, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        root.rowconfigure(0, weight=1)

        # Crea o configura un elemento de la interfaz gráfica.
        self.left_card = ttk.Frame(root, style="Card.TFrame", padding=16)
        # Coloca visualmente el elemento dentro de la ventana.
        self.left_card.grid(row=0, column=0, sticky="ns", padx=(0, 14))
        # Asigna o actualiza el valor de self.left_card.configure(width.
        self.left_card.configure(width=340)

        # Crea o configura un elemento de la interfaz gráfica.
        self.right_card = ttk.Frame(root, style="Card.TFrame", padding=12)
        # Coloca visualmente el elemento dentro de la ventana.
        self.right_card.grid(row=0, column=1, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        self.right_card.columnconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        self.right_card.rowconfigure(0, weight=1)

        # Ejecuta una llamada a función o método.
        self._construir_panel_izquierdo()
        # Ejecuta una llamada a función o método.
        self._construir_pestanas()

    # Define la función o método _entrada_con_boton.
    def _entrada_con_boton(self, padre: ttk.Frame, etiqueta: str, variable: tk.StringVar, comando) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(padre, text=etiqueta).pack(anchor="w", pady=(8, 3))
        # Crea o configura un elemento de la interfaz gráfica.
        line = ttk.Frame(padre, style="Card.TFrame")
        # Coloca visualmente el elemento dentro de la ventana.
        line.pack(fill="x")
        # Crea o configura un elemento de la interfaz gráfica.
        entry = ttk.Entry(line, textvariable=variable)
        # Coloca visualmente el elemento dentro de la ventana.
        entry.pack(side="left", fill="x", expand=True)
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Button(line, text="Ruta...", command=comando).pack(side="left", padx=(6, 0))

    # Define la función o método _construir_panel_izquierdo.
    def _construir_panel_izquierdo(self) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(self.left_card, text="Configuración", style="CardTitle.TLabel").pack(anchor="w")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(self.left_card, text="Carga un CSV, elige clase, método y tipo de prueba.", style="Muted.TLabel").pack(anchor="w", pady=(2, 8))

        # Crea o configura un elemento de la interfaz gráfica.
        self.dataset_path_var = tk.StringVar()
        # Crea o configura un elemento de la interfaz gráfica.
        self.external_path_var = tk.StringVar()
        # Crea o configura un elemento de la interfaz gráfica.
        self.class_var = tk.StringVar()
        # Crea o configura un elemento de la interfaz gráfica.
        self.train_percent_var = tk.IntVar(value=70)
        # Crea o configura un elemento de la interfaz gráfica.
        self.method_var = tk.StringVar(value="gaussiana")
        # Crea o configura un elemento de la interfaz gráfica.
        self.bins_var = tk.IntVar(value=4)
        # Crea o configura un elemento de la interfaz gráfica.
        self.alpha_var = tk.DoubleVar(value=1.0)
        # Crea o configura un elemento de la interfaz gráfica.
        self.seed_var = tk.IntVar(value=76)
        # Crea o configura un elemento de la interfaz gráfica.
        self.test_mode_var = tk.StringVar(value="same")

        # Ejecuta una llamada a función o método.
        self._entrada_con_boton(self.left_card, "Dataset de entrenamiento (.csv)", self.dataset_path_var, self._buscar_dataset)

        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(self.left_card, text="Atributo de clase").pack(anchor="w", pady=(10, 3))
        # Crea o configura un elemento de la interfaz gráfica.
        self.class_combo = ttk.Combobox(self.left_card, textvariable=self.class_var, state="readonly", values=[])
        # Coloca visualmente el elemento dentro de la ventana.
        self.class_combo.pack(fill="x")

        # Crea o configura un elemento de la interfaz gráfica.
        group = ttk.LabelFrame(self.left_card, text="Pruebas", padding=10)
        # Coloca visualmente el elemento dentro de la ventana.
        group.pack(fill="x", pady=(12, 6))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Radiobutton(group, text="Mismo dataset: validación simple", variable=self.test_mode_var, value="same").pack(anchor="w")
        # Crea o configura un elemento de la interfaz gráfica.
        row = ttk.Frame(group)
        # Coloca visualmente el elemento dentro de la ventana.
        row.pack(fill="x", pady=(6, 0))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(row, text="% entrenamiento:").pack(side="left")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Spinbox(row, from_=1, to=99, textvariable=self.train_percent_var, width=6).pack(side="left", padx=(6, 12))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(row, text="Semilla:").pack(side="left")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Spinbox(row, from_=0, to=9999, textvariable=self.seed_var, width=7).pack(side="left", padx=(6, 0))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Radiobutton(group, text="Archivo de pruebas externo", variable=self.test_mode_var, value="external").pack(anchor="w", pady=(10, 0))
        # Crea o configura un elemento de la interfaz gráfica.
        ext_line = ttk.Frame(group)
        # Coloca visualmente el elemento dentro de la ventana.
        ext_line.pack(fill="x", pady=(6, 0))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Entry(ext_line, textvariable=self.external_path_var).pack(side="left", fill="x", expand=True)
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Button(ext_line, text="Ruta...", command=self._buscar_externo).pack(side="left", padx=(6, 0))

        # Crea o configura un elemento de la interfaz gráfica.
        cfg = ttk.LabelFrame(self.left_card, text="Probabilidades", padding=10)
        # Coloca visualmente el elemento dentro de la ventana.
        cfg.pack(fill="x", pady=(8, 6))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(cfg, text="Variables continuas").pack(anchor="w")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Combobox(
            # Línea de código necesaria para completar el flujo del programa.
            cfg,
            # Asigna o actualiza el valor de textvariable.
            textvariable=self.method_var,
            # Asigna o actualiza el valor de state.
            state="readonly",
            # Asigna o actualiza el valor de values.
            values=["gaussiana", "ancho_igual", "frecuencia_igual"],
        # Coloca visualmente el elemento dentro de la ventana.
        ).pack(fill="x", pady=(3, 8))
        # Crea o configura un elemento de la interfaz gráfica.
        row2 = ttk.Frame(cfg)
        # Coloca visualmente el elemento dentro de la ventana.
        row2.pack(fill="x", pady=(2, 0))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(row2, text="Intervalos:").pack(side="left")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Spinbox(row2, from_=2, to=50, textvariable=self.bins_var, width=7).pack(side="left", padx=(6, 12))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(row2, text="Alpha:").pack(side="left")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Spinbox(row2, from_=0.1, to=20.0, increment=0.1, textvariable=self.alpha_var, width=7).pack(side="left", padx=(6, 0))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(cfg, text="Laplace se aplica a variables discretas y continuas discretizadas.", style="Muted.TLabel").pack(anchor="w", pady=(8, 0))

        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Button(self.left_card, text="Analizar / Entrenar", style="Primary.TButton", command=self._ejecutar_analisis).pack(fill="x", pady=(14, 6))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Button(self.left_card, text="Exportar reporte TXT", command=self._exportar_reporte).pack(fill="x", pady=(0, 6))
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Button(self.left_card, text="Limpiar resultados", command=self._limpiar_resultados).pack(fill="x")

        # Crea o configura un elemento de la interfaz gráfica.
        self.status_var = tk.StringVar(value="Listo. Carga un dataset para comenzar.")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(self.left_card, textvariable=self.status_var, style="Muted.TLabel", wraplength=300).pack(anchor="w", pady=(14, 0))

    # Define la función o método _construir_pestanas.
    def _construir_pestanas(self) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        self.tabs = ttk.Notebook(self.right_card)
        # Coloca visualmente el elemento dentro de la ventana.
        self.tabs.grid(row=0, column=0, sticky="nsew")

        # Crea o configura un elemento de la interfaz gráfica.
        self.tab_confusion = ttk.Frame(self.tabs, padding=10)
        # Crea o configura un elemento de la interfaz gráfica.
        self.tab_results = ttk.Frame(self.tabs, padding=10)
        # Crea o configura un elemento de la interfaz gráfica.
        self.tab_predictions = ttk.Frame(self.tabs, padding=10)
        # Crea o configura un elemento de la interfaz gráfica.
        self.tab_manual = ttk.Frame(self.tabs, padding=10)
        # Crea o configura un elemento de la interfaz gráfica.
        self.tab_dataset = ttk.Frame(self.tabs, padding=10)
        # Recorre una colección elemento por elemento.
        for tab in (self.tab_confusion, self.tab_results, self.tab_predictions, self.tab_manual, self.tab_dataset):
            # Asigna un valor o parámetro necesario para el proceso.
            tab.columnconfigure(0, weight=1)
            # Asigna un valor o parámetro necesario para el proceso.
            tab.rowconfigure(0, weight=1)

        # Construye o muestra la matriz de confusión.
        self.tabs.add(self.tab_confusion, text="Matriz de confusión")
        # Asigna un valor o parámetro necesario para el proceso.
        self.tabs.add(self.tab_results, text="Métricas")
        # Asigna un valor o parámetro necesario para el proceso.
        self.tabs.add(self.tab_predictions, text="Predicciones")
        # Asigna un valor o parámetro necesario para el proceso.
        self.tabs.add(self.tab_manual, text="Cálculo manual")
        # Asigna un valor o parámetro necesario para el proceso.
        self.tabs.add(self.tab_dataset, text="Dataset")

        # Ejecuta una llamada a función o método.
        self._construir_pestana_confusion()
        # Ejecuta una llamada a función o método.
        self._construir_pestana_resultados()
        # Ejecuta una llamada a función o método.
        self._construir_pestana_predicciones()
        # Ejecuta una llamada a función o método.
        self._construir_pestana_manual()
        # Ejecuta una llamada a función o método.
        self._construir_pestana_dataset()

    # Define la función o método _construir_pestana_confusion.
    def _construir_pestana_confusion(self) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        main = ttk.Frame(self.tab_confusion)
        # Coloca visualmente el elemento dentro de la ventana.
        main.grid(row=0, column=0, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        main.columnconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        main.rowconfigure(2, weight=1)

        # Crea o configura un elemento de la interfaz gráfica.
        self.confusion_title_var = tk.StringVar(value="Ejecuta el análisis para construir la matriz de confusión.")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(main, textvariable=self.confusion_title_var, font=("Segoe UI", 13, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 4))

        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(
            # Línea de código necesaria para completar el flujo del programa.
            main,
            # Asigna o actualiza el valor de text.
            text="Filas = clase real. Columnas = clase predicha. La diagonal representa los aciertos y las celdas fuera de la diagonal son errores.",
            # Asigna o actualiza el valor de style.
            style="Muted.TLabel",
            # Asigna o actualiza el valor de wraplength.
            wraplength=820,
        # Coloca visualmente el elemento dentro de la ventana.
        ).grid(row=1, column=0, sticky="w", pady=(0, 8))

        # Crea o configura un elemento de la interfaz gráfica.
        contenido = ttk.Frame(main)
        # Coloca visualmente el elemento dentro de la ventana.
        contenido.grid(row=2, column=0, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        contenido.columnconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        contenido.rowconfigure(0, weight=0)
        # Asigna un valor o parámetro necesario para el proceso.
        contenido.rowconfigure(1, weight=1)

        # Crea o configura un elemento de la interfaz gráfica.
        self.confusion_visual_frame = ttk.LabelFrame(contenido, text="Tabla principal", padding=12)
        # Coloca visualmente el elemento dentro de la ventana.
        self.confusion_visual_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        # Crea o configura un elemento de la interfaz gráfica.
        detail_frame = ttk.LabelFrame(contenido, text="Lectura manual de la matriz", padding=8)
        # Coloca visualmente el elemento dentro de la ventana.
        detail_frame.grid(row=1, column=0, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        detail_frame.rowconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        detail_frame.columnconfigure(0, weight=1)
        # Crea o configura un elemento de la interfaz gráfica.
        self.confusion_detail_text = tk.Text(detail_frame, wrap="word", height=10, font=("Consolas", 10), bg="#ffffff", fg="#111827")
        # Coloca visualmente el elemento dentro de la ventana.
        self.confusion_detail_text.grid(row=0, column=0, sticky="nsew")
        # Crea o configura un elemento de la interfaz gráfica.
        detail_scroll = ttk.Scrollbar(detail_frame, orient="vertical", command=self.confusion_detail_text.yview)
        # Asigna o actualiza el valor de self.confusion_detail_text.configure(yscrollcommand.
        self.confusion_detail_text.configure(yscrollcommand=detail_scroll.set)
        # Coloca visualmente el elemento dentro de la ventana.
        detail_scroll.grid(row=0, column=1, sticky="ns")
        # Construye o muestra la matriz de confusión.
        self._mostrar_sin_confusion("Todavía no hay matriz. Ejecuta una validación simple o usa un archivo externo que incluya la columna real de clase.")

    # Define la función o método _construir_pestana_resultados.
    def _construir_pestana_resultados(self) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        main = ttk.Frame(self.tab_results)
        # Coloca visualmente el elemento dentro de la ventana.
        main.grid(row=0, column=0, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        main.columnconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        main.columnconfigure(1, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        main.rowconfigure(1, weight=1)

        # Crea o configura un elemento de la interfaz gráfica.
        self.summary_var = tk.StringVar(value="Ejecuta el análisis para ver métricas.")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(main, textvariable=self.summary_var, font=("Segoe UI", 12, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))

        # Crea o configura un elemento de la interfaz gráfica.
        matrix_frame = ttk.LabelFrame(main, text="Matriz de confusión", padding=8)
        # Coloca visualmente el elemento dentro de la ventana.
        matrix_frame.grid(row=1, column=0, sticky="nsew", padx=(0, 8))
        # Asigna un valor o parámetro necesario para el proceso.
        matrix_frame.rowconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        matrix_frame.columnconfigure(0, weight=1)
        # Crea o configura un elemento de la interfaz gráfica.
        self.matrix_tree = ttk.Treeview(matrix_frame, show="headings")
        # Coloca visualmente el elemento dentro de la ventana.
        self.matrix_tree.grid(row=0, column=0, sticky="nsew")
        # Ejecuta una llamada a función o método.
        self._agregar_barras_desplazamiento(matrix_frame, self.matrix_tree)

        # Crea o configura un elemento de la interfaz gráfica.
        metrics_frame = ttk.LabelFrame(main, text="Métricas por clase", padding=8)
        # Coloca visualmente el elemento dentro de la ventana.
        metrics_frame.grid(row=1, column=1, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        metrics_frame.rowconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        metrics_frame.columnconfigure(0, weight=1)
        # Crea o configura un elemento de la interfaz gráfica.
        self.metrics_tree = ttk.Treeview(metrics_frame, show="headings")
        # Coloca visualmente el elemento dentro de la ventana.
        self.metrics_tree.grid(row=0, column=0, sticky="nsew")
        # Ejecuta una llamada a función o método.
        self._agregar_barras_desplazamiento(metrics_frame, self.metrics_tree)

    # Define la función o método _construir_pestana_predicciones.
    def _construir_pestana_predicciones(self) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        marco = ttk.LabelFrame(self.tab_predictions, text="Instancias clasificadas", padding=8)
        # Coloca visualmente el elemento dentro de la ventana.
        marco.grid(row=0, column=0, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        marco.rowconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        marco.columnconfigure(0, weight=1)
        # Crea o configura un elemento de la interfaz gráfica.
        self.pred_tree = ttk.Treeview(marco, show="headings")
        # Coloca visualmente el elemento dentro de la ventana.
        self.pred_tree.grid(row=0, column=0, sticky="nsew")
        # Ejecuta una llamada a función o método.
        self._agregar_barras_desplazamiento(marco, self.pred_tree)

    # Define la función o método _construir_pestana_manual.
    def _construir_pestana_manual(self) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        marco = ttk.LabelFrame(self.tab_manual, text="Operaciones aprendidas por el modelo", padding=8)
        # Coloca visualmente el elemento dentro de la ventana.
        marco.grid(row=0, column=0, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        marco.rowconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        marco.columnconfigure(0, weight=1)
        # Crea o configura un elemento de la interfaz gráfica.
        self.manual_text = tk.Text(marco, wrap="none", font=("Consolas", 10), bg="#111827", fg="#e5e7eb", insertbackground="white")
        # Coloca visualmente el elemento dentro de la ventana.
        self.manual_text.grid(row=0, column=0, sticky="nsew")
        # Crea o configura un elemento de la interfaz gráfica.
        yscroll = ttk.Scrollbar(marco, orient="vertical", command=self.manual_text.yview)
        # Crea o configura un elemento de la interfaz gráfica.
        xscroll = ttk.Scrollbar(marco, orient="horizontal", command=self.manual_text.xview)
        # Asigna o actualiza el valor de self.manual_text.configure(yscrollcommand.
        self.manual_text.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        # Coloca visualmente el elemento dentro de la ventana.
        yscroll.grid(row=0, column=1, sticky="ns")
        # Coloca visualmente el elemento dentro de la ventana.
        xscroll.grid(row=1, column=0, sticky="ew")
        # Calcula o almacena probabilidades usadas por el clasificador.
        self.manual_text.insert("end", "Aquí se mostrarán las probabilidades a priori, conteos, medias, varianzas e intervalos.\n")
        # Asigna o actualiza el valor de self.manual_text.configure(state.
        self.manual_text.configure(state="disabled")

    # Define la función o método _construir_pestana_dataset.
    def _construir_pestana_dataset(self) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        main = ttk.Frame(self.tab_dataset)
        # Coloca visualmente el elemento dentro de la ventana.
        main.grid(row=0, column=0, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        main.rowconfigure(1, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        main.columnconfigure(0, weight=1)
        # Crea o configura un elemento de la interfaz gráfica.
        self.dataset_info_var = tk.StringVar(value="Carga un dataset para ver su estructura.")
        # Crea o configura un elemento de la interfaz gráfica.
        ttk.Label(main, textvariable=self.dataset_info_var, font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 8))
        # Crea o configura un elemento de la interfaz gráfica.
        marco = ttk.LabelFrame(main, text="Vista previa", padding=8)
        # Coloca visualmente el elemento dentro de la ventana.
        marco.grid(row=1, column=0, sticky="nsew")
        # Asigna un valor o parámetro necesario para el proceso.
        marco.rowconfigure(0, weight=1)
        # Asigna un valor o parámetro necesario para el proceso.
        marco.columnconfigure(0, weight=1)
        # Crea o configura un elemento de la interfaz gráfica.
        self.dataset_tree = ttk.Treeview(marco, show="headings")
        # Coloca visualmente el elemento dentro de la ventana.
        self.dataset_tree.grid(row=0, column=0, sticky="nsew")
        # Ejecuta una llamada a función o método.
        self._agregar_barras_desplazamiento(marco, self.dataset_tree)

    # Define la función o método _agregar_barras_desplazamiento.
    def _agregar_barras_desplazamiento(self, padre: ttk.Frame, tabla: ttk.Treeview) -> None:
        # Crea o configura un elemento de la interfaz gráfica.
        yscroll = ttk.Scrollbar(padre, orient="vertical", command=tabla.yview)
        # Crea o configura un elemento de la interfaz gráfica.
        xscroll = ttk.Scrollbar(padre, orient="horizontal", command=tabla.xview)
        # Asigna o actualiza el valor de tabla.configure(yscrollcommand.
        tabla.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        # Coloca visualmente el elemento dentro de la ventana.
        yscroll.grid(row=0, column=1, sticky="ns")
        # Coloca visualmente el elemento dentro de la ventana.
        xscroll.grid(row=1, column=0, sticky="ew")

    # Define la función o método _buscar_dataset.
    def _buscar_dataset(self) -> None:
        # Abre una ventana para seleccionar o guardar archivos.
        ruta = filedialog.askopenfilename(title="Seleccionar dataset", filetypes=[("CSV", "*.csv")])
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if ruta:
            # Ejecuta una llamada a función o método.
            self.dataset_path_var.set(ruta)
            # Ejecuta una llamada a función o método.
            self._cargar_vista_previa_dataset(ruta)

    # Define la función o método _buscar_externo.
    def _buscar_externo(self) -> None:
        # Abre una ventana para seleccionar o guardar archivos.
        ruta = filedialog.askopenfilename(title="Seleccionar archivo externo", filetypes=[("CSV", "*.csv")])
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if ruta:
            # Ejecuta una llamada a función o método.
            self.external_path_var.set(ruta)
            # Ejecuta una llamada a función o método.
            self.test_mode_var.set("external")

    # Define la función o método _cargar_vista_previa_dataset.
    def _cargar_vista_previa_dataset(self, ruta: str) -> None:
        # Inicia un bloque protegido para capturar errores controladamente.
        try:
            # Lee un archivo CSV desde la capa de infraestructura.
            encabezados, registros = leer_csv(ruta)
            # Asigna o actualiza el valor de self.dataset_headers.
            self.dataset_headers = encabezados
            # Asigna o actualiza el valor de self.class_combo.configure(values.
            self.class_combo.configure(values=encabezados)
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if encabezados:
                # Ejecuta una llamada a función o método.
                self.class_var.set(encabezados[-1])
            # Ejecuta una llamada a función o método.
            self._llenar_tabla(self.dataset_tree, encabezados, registros[:80])
            # Obtiene la cantidad de elementos para validar o calcular.
            self.dataset_info_var.set(f"Columnas: {len(encabezados)} | Filas: {len(registros)} | Vista previa: primeras {min(80, len(registros))} filas")
            # Ejecuta una llamada a función o método.
            self.status_var.set("Dataset cargado. Revisa que la columna de clase esté correcta.")
        # Captura un error específico para mostrar un mensaje o aplicar una solución.
        except Exception as exc:
            # Muestra un mensaje emergente al usuario.
            messagebox.showerror("Error al cargar dataset", str(exc))

    # Define la función o método _ejecutar_analisis.
    def _ejecutar_analisis(self) -> None:
        # Inicia un bloque protegido para capturar errores controladamente.
        try:
            # Asigna o actualiza el valor de ruta_dataset.
            ruta_dataset = self.dataset_path_var.get().strip()
            # Asigna o actualiza el valor de class_col.
            class_col = self.class_var.get().strip()
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if not ruta_dataset:
                # Detiene el proceso y lanza un error controlado con un mensaje claro.
                raise ErrorValidacion("Selecciona un dataset de entrenamiento.")
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if not class_col:
                # Detiene el proceso y lanza un error controlado con un mensaje claro.
                raise ErrorValidacion("Selecciona el atributo de clase.")
            # Asigna o actualiza el valor de metodo.
            metodo = self.method_var.get()
            # Asigna o actualiza el valor de intervalos.
            intervalos = int(self.bins_var.get())
            # Guarda o utiliza el valor alpha del suavizado de Laplace.
            alpha = float(self.alpha_var.get())
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if self.test_mode_var.get() == "same":
                # Asigna o actualiza el valor de resultado.
                resultado = self.service.ejecutar_validacion_mismo_dataset(
                    # Asigna o actualiza el valor de ruta_dataset.
                    ruta_dataset=ruta_dataset,
                    # Asigna o actualiza el valor de columna_clase.
                    columna_clase=class_col,
                    # Asigna o actualiza el valor de porcentaje_entrenamiento.
                    porcentaje_entrenamiento=int(self.train_percent_var.get()),
                    # Asigna o actualiza el valor de metodo_continuas.
                    metodo_continuas=metodo,
                    # Asigna o actualiza el valor de intervalos.
                    intervalos=intervalos,
                    # Guarda o utiliza el valor alpha del suavizado de Laplace.
                    alpha=alpha,
                    # Asigna o actualiza el valor de seed.
                    seed=int(self.seed_var.get()),
                # Ejecuta una llamada a función o método.
                )
            # Ejecuta este bloque cuando las condiciones anteriores no se cumplieron.
            else:
                # Asigna o actualiza el valor de ruta_externa.
                ruta_externa = self.external_path_var.get().strip()
                # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
                if not ruta_externa:
                    # Detiene el proceso y lanza un error controlado con un mensaje claro.
                    raise ErrorValidacion("Selecciona un archivo externo de prueba.")
                # Asigna o actualiza el valor de resultado.
                resultado = self.service.ejecutar_prediccion_archivo_externo(
                    # Asigna o actualiza el valor de ruta_dataset.
                    ruta_dataset=ruta_dataset,
                    # Asigna o actualiza el valor de ruta_externa.
                    ruta_externa=ruta_externa,
                    # Asigna o actualiza el valor de columna_clase.
                    columna_clase=class_col,
                    # Asigna o actualiza el valor de metodo_continuas.
                    metodo_continuas=metodo,
                    # Asigna o actualiza el valor de intervalos.
                    intervalos=intervalos,
                    # Guarda o utiliza el valor alpha del suavizado de Laplace.
                    alpha=alpha,
                # Ejecuta una llamada a función o método.
                )
            # Asigna o actualiza el valor de self.last_result.
            self.last_result = resultado
            # Ejecuta una llamada a función o método.
            self._mostrar_resultado(resultado)
            # Ejecuta una llamada a función o método.
            self.status_var.set("Análisis completado correctamente.")
        # Captura un error específico para mostrar un mensaje o aplicar una solución.
        except ErrorValidacion as exc:
            # Muestra un mensaje emergente al usuario.
            messagebox.showwarning("Validación", str(exc))
            # Ejecuta una llamada a función o método.
            self.status_var.set("Corrige la validación indicada.")
        # Captura un error específico para mostrar un mensaje o aplicar una solución.
        except Exception as exc:
            # Muestra un mensaje emergente al usuario.
            messagebox.showerror("Error", f"Ocurrió un error inesperado:\n{exc}")
            # Ejecuta una llamada a función o método.
            self.status_var.set("Ocurrió un error. Revisa el CSV y los parámetros.")

    # Define la función o método _mostrar_resultado.
    def _mostrar_resultado(self, resultado: ResultadoEvaluacion) -> None:
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if resultado.metricas is not None:
            # Asigna o actualiza el valor de m.
            m = resultado.metricas
            # Línea de código necesaria para completar el flujo del programa.
            self.summary_var.set(
                # Calcula o muestra una métrica de evaluación del modelo.
                f"Accuracy: {m.exactitud:.4f} | Macro precisión: {m.macro_precision:.4f} | "
                # Calcula o muestra una métrica de evaluación del modelo.
                f"Macro recall: {m.macro_sensibilidad:.4f} | Macro F1: {m.macro_f1:.4f} | Total prueba: {m.total}"
            # Ejecuta una llamada a función o método.
            )
            # Asigna o actualiza el valor de matrix_rows.
            matrix_rows = []
            # Recorre una colección elemento por elemento.
            for etiqueta, row in zip(m.etiquetas, m.matriz):
                # Asigna o actualiza el valor de item.
                item = {"Real \\ Pred": etiqueta}
                # Recorre una colección elemento por elemento.
                for col_label, value in zip(m.etiquetas, row):
                    # Asigna o actualiza el valor de item[col_label].
                    item[col_label] = str(value)
                # Agrega un nuevo elemento a una lista.
                matrix_rows.append(item)
            # Ejecuta una llamada a función o método.
            self._llenar_tabla(self.matrix_tree, ["Real \\ Pred"] + m.etiquetas, matrix_rows)
            # Asigna o actualiza el valor de metric_rows.
            metric_rows = [
                # Línea de código necesaria para completar el flujo del programa.
                {
                    # Línea de código necesaria para completar el flujo del programa.
                    "Clase": item.etiqueta,
                    # Calcula o muestra una métrica de evaluación del modelo.
                    "Precisión": f"{item.precision:.4f}",
                    # Calcula o muestra una métrica de evaluación del modelo.
                    "Recall": f"{item.recall:.4f}",
                    # Calcula o muestra una métrica de evaluación del modelo.
                    "Especificidad": f"{item.especificidad:.4f}",
                    # Calcula o muestra una métrica de evaluación del modelo.
                    "F1": f"{item.f1:.4f}",
                    # Línea de código necesaria para completar el flujo del programa.
                    "Soporte": str(item.soporte),
                # Línea de código necesaria para completar el flujo del programa.
                }
                # Recorre una colección elemento por elemento.
                for item in m.por_clase
            # Línea de código necesaria para completar el flujo del programa.
            ]
            # Agrega un nuevo elemento a una lista.
            metric_rows.append(
                # Línea de código necesaria para completar el flujo del programa.
                {
                    # Línea de código necesaria para completar el flujo del programa.
                    "Clase": "PROMEDIO MACRO",
                    # Calcula o muestra una métrica de evaluación del modelo.
                    "Precisión": f"{m.macro_precision:.4f}",
                    # Calcula o muestra una métrica de evaluación del modelo.
                    "Recall": f"{m.macro_sensibilidad:.4f}",
                    # Calcula o muestra una métrica de evaluación del modelo.
                    "Especificidad": f"{m.macro_especificidad:.4f}",
                    # Calcula o muestra una métrica de evaluación del modelo.
                    "F1": f"{m.macro_f1:.4f}",
                    # Línea de código necesaria para completar el flujo del programa.
                    "Soporte": str(m.total),
                # Línea de código necesaria para completar el flujo del programa.
                }
            # Ejecuta una llamada a función o método.
            )
            # Calcula o muestra una métrica de evaluación del modelo.
            self._llenar_tabla(self.metrics_tree, ["Clase", "Precisión", "Recall", "Especificidad", "F1", "Soporte"], metric_rows)
            # Construye o muestra la matriz de confusión.
            self._mostrar_matriz_confusion_visual(m)
        # Ejecuta este bloque cuando las condiciones anteriores no se cumplieron.
        else:
            # Ejecuta una llamada a función o método.
            self.summary_var.set("Archivo externo sin columna de clase real: se muestran predicciones, pero no métricas.")
            # Ejecuta una llamada a función o método.
            self._llenar_tabla(self.matrix_tree, [], [])
            # Ejecuta una llamada a función o método.
            self._llenar_tabla(self.metrics_tree, [], [])
            # Línea de código necesaria para completar el flujo del programa.
            self._mostrar_sin_confusion(
                # Construye o muestra la matriz de confusión.
                "No se pudo calcular la matriz de confusión porque el archivo externo no trae la columna de clase real. "
                # Construye o muestra la matriz de confusión.
                "Para obtener matriz, precisión, recall, especificidad, F1 y exactitud, usa validación simple o un archivo externo con clase real."
            # Ejecuta una llamada a función o método.
            )

        # Asigna o actualiza el valor de pred_headers.
        pred_headers = list(resultado.prediction_table[0].keys()) if resultado.prediction_table else []
        # Ejecuta una llamada a función o método.
        self._llenar_tabla(self.pred_tree, pred_headers, resultado.prediction_table)
        # Une varios textos en una sola cadena.
        self._establecer_texto_manual("\n".join(resultado.modelo.lineas_resumen_manual()))
        # Ejecuta una llamada a función o método.
        self.tabs.select(self.tab_confusion)

    # Define la función o método _mostrar_sin_confusion.
    def _mostrar_sin_confusion(self, mensaje: str) -> None:
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if not hasattr(self, "confusion_visual_frame"):
            # Termina la ejecución de la función sin devolver un valor específico.
            return
        # Recorre una colección elemento por elemento.
        for child in self.confusion_visual_frame.winfo_children():
            # Ejecuta una llamada a función o método.
            child.destroy()
        # Construye o muestra la matriz de confusión.
        self.confusion_title_var.set("Matriz de confusión no disponible")
        # Crea o configura un elemento de la interfaz gráfica.
        tk.Label(
            # Línea de código necesaria para completar el flujo del programa.
            self.confusion_visual_frame,
            # Asigna o actualiza el valor de text.
            text=mensaje,
            # Asigna o actualiza el valor de bg.
            bg="#ffffff",
            # Asigna o actualiza el valor de fg.
            fg="#374151",
            # Asigna o actualiza el valor de font.
            font=("Segoe UI", 10),
            # Asigna o actualiza el valor de anchor.
            anchor="w",
            # Asigna o actualiza el valor de justify.
            justify="left",
            # Asigna o actualiza el valor de wraplength.
            wraplength=760,
            # Asigna o actualiza el valor de padx.
            padx=10,
            # Asigna o actualiza el valor de pady.
            pady=10,
        # Coloca visualmente el elemento dentro de la ventana.
        ).grid(row=0, column=0, sticky="ew")
        # Ejecuta una llamada a función o método.
        self._establecer_detalle_confusion(mensaje)

    # Define la función o método _mostrar_matriz_confusion_visual.
    def _mostrar_matriz_confusion_visual(self, metricas: ResultadoMetricas) -> None:
        # Recorre una colección elemento por elemento.
        for child in self.confusion_visual_frame.winfo_children():
            # Ejecuta una llamada a función o método.
            child.destroy()

        # Línea de código necesaria para completar el flujo del programa.
        self.confusion_title_var.set(
            # Construye o muestra la matriz de confusión.
            f"Matriz de confusión calculada manualmente | Total: {metricas.total} | Accuracy: {metricas.exactitud:.4f}"
        # Ejecuta una llamada a función o método.
        )

        # Asigna o actualiza el valor de etiquetas.
        etiquetas = metricas.etiquetas
        # Construye o muestra la matriz de confusión.
        matriz = metricas.matriz
        # Construye o muestra la matriz de confusión.
        row_totals = [sum(row) for row in matriz]
        # Obtiene la cantidad de elementos para validar o calcular.
        col_totals = [sum(matriz[row][col] for row in range(len(etiquetas))) for col in range(len(etiquetas))]
        # Asigna o actualiza el valor de grand_total.
        grand_total = sum(row_totals)

        # Define la función o método crear_celda.
        def crear_celda(row: int, col: int, text: str, fondo: str, negrita: bool = False) -> None:
            # Asigna o actualiza el valor de font.
            font = ("Segoe UI", 10, "bold") if negrita else ("Segoe UI", 10)
            # Crea o configura un elemento de la interfaz gráfica.
            etiqueta = tk.Label(
                # Línea de código necesaria para completar el flujo del programa.
                self.confusion_visual_frame,
                # Asigna o actualiza el valor de text.
                text=text,
                # Asigna o actualiza el valor de bg.
                bg=fondo,
                # Asigna o actualiza el valor de fg.
                fg="#111827",
                # Asigna o actualiza el valor de font.
                font=font,
                # Asigna o actualiza el valor de relief.
                relief="solid",
                # Asigna o actualiza el valor de bd.
                bd=1,
                # Asigna o actualiza el valor de padx.
                padx=10,
                # Asigna o actualiza el valor de pady.
                pady=8,
                # Asigna o actualiza el valor de width.
                width=10,
            # Ejecuta una llamada a función o método.
            )
            # Coloca visualmente el elemento dentro de la ventana.
            etiqueta.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)

        # Ejecuta una llamada a función o método.
        crear_celda(0, 0, "Real \\ Pred", "#dbeafe", True)
        # Recorre una colección elemento por elemento.
        for j, etiqueta in enumerate(etiquetas, start=1):
            # Ejecuta una llamada a función o método.
            crear_celda(0, j, f"Pred: {etiqueta}", "#dbeafe", True)
        # Obtiene la cantidad de elementos para validar o calcular.
        crear_celda(0, len(etiquetas) + 1, "Total real", "#dbeafe", True)

        # Recorre una colección elemento por elemento.
        for i, etiqueta in enumerate(etiquetas, start=1):
            # Ejecuta una llamada a función o método.
            crear_celda(i, 0, f"Real: {etiqueta}", "#dbeafe", True)
            # Recorre una colección elemento por elemento.
            for j, value in enumerate(matriz[i - 1], start=1):
                # Asigna o actualiza el valor de fondo.
                fondo = "#dcfce7" if i == j else ("#fee2e2" if value else "#ffffff")
                # Asigna un valor o parámetro necesario para el proceso.
                crear_celda(i, j, str(value), fondo, i == j)
            # Obtiene la cantidad de elementos para validar o calcular.
            crear_celda(i, len(etiquetas) + 1, str(row_totals[i - 1]), "#f3f4f6", True)

        # Obtiene la cantidad de elementos para validar o calcular.
        total_row = len(etiquetas) + 1
        # Ejecuta una llamada a función o método.
        crear_celda(total_row, 0, "Total predicho", "#dbeafe", True)
        # Recorre una colección elemento por elemento.
        for j, value in enumerate(col_totals, start=1):
            # Ejecuta una llamada a función o método.
            crear_celda(total_row, j, str(value), "#f3f4f6", True)
        # Obtiene la cantidad de elementos para validar o calcular.
        crear_celda(total_row, len(etiquetas) + 1, str(grand_total), "#bfdbfe", True)

        # Recorre una colección elemento por elemento.
        for i in range(len(etiquetas) + 2):
            # Asigna un valor o parámetro necesario para el proceso.
            self.confusion_visual_frame.rowconfigure(i, weight=1)
        # Recorre una colección elemento por elemento.
        for j in range(len(etiquetas) + 2):
            # Asigna un valor o parámetro necesario para el proceso.
            self.confusion_visual_frame.columnconfigure(j, weight=1)

        # Une varios textos en una sola cadena.
        self._establecer_detalle_confusion("\n".join(self._lineas_explicacion_confusion(metricas)))

    # Define la función o método _lineas_explicacion_confusion.
    def _lineas_explicacion_confusion(self, metricas: ResultadoMetricas) -> List[str]:
        # Asigna un valor o parámetro necesario para el proceso.
        lineas: List[str] = []
        # Agrega un nuevo elemento a una lista.
        lineas.append("Cómo leer esta matriz:")
        # Agrega un nuevo elemento a una lista.
        lineas.append("- Cada fila representa la clase real tomada del dataset de prueba.")
        # Agrega un nuevo elemento a una lista.
        lineas.append("- Cada columna representa la clase predicha por el clasificador Bayes Ingenuo.")
        # Agrega un nuevo elemento a una lista.
        lineas.append("- Los valores de la diagonal son aciertos. Los valores fuera de la diagonal son errores.")
        # Agrega un nuevo elemento a una lista.
        lineas.append("")

        # Obtiene la cantidad de elementos para validar o calcular.
        total_correct = sum(metricas.matriz[i][i] for i in range(len(metricas.etiquetas)))
        # Asigna o actualiza el valor de total_errors.
        total_errors = metricas.total - total_correct
        # Agrega un nuevo elemento a una lista.
        lineas.append(f"Aciertos totales: {total_correct}")
        # Agrega un nuevo elemento a una lista.
        lineas.append(f"Errores totales: {total_errors}")
        # Agrega un nuevo elemento a una lista.
        lineas.append(f"Accuracy = aciertos / total = {total_correct} / {metricas.total} = {metricas.exactitud:.4f}")
        # Agrega un nuevo elemento a una lista.
        lineas.append("")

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
            # Agrega un nuevo elemento a una lista.
            lineas.append(f"Clase '{etiqueta}' contra el resto:")
            # Agrega un nuevo elemento a una lista.
            lineas.append(f"  TP={tp}, FP={fp}, FN={fn}, TN={tn}")
            # Agrega un nuevo elemento a una lista.
            lineas.append(f"  Precisión={metricas.por_clase[i].precision:.4f}, Recall={metricas.por_clase[i].recall:.4f}, Especificidad={metricas.por_clase[i].especificidad:.4f}, F1={metricas.por_clase[i].f1:.4f}")
        # Devuelve el resultado calculado al lugar donde se llamó la función.
        return lineas

    # Define la función o método _establecer_detalle_confusion.
    def _establecer_detalle_confusion(self, contenido: str) -> None:
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if not hasattr(self, "confusion_detail_text"):
            # Termina la ejecución de la función sin devolver un valor específico.
            return
        # Asigna o actualiza el valor de self.confusion_detail_text.configure(state.
        self.confusion_detail_text.configure(state="normal")
        # Ejecuta una llamada a función o método.
        self.confusion_detail_text.delete("1.0", "end")
        # Ejecuta una llamada a función o método.
        self.confusion_detail_text.insert("end", contenido)
        # Asigna o actualiza el valor de self.confusion_detail_text.configure(state.
        self.confusion_detail_text.configure(state="disabled")

    # Define la función o método _llenar_tabla.
    def _llenar_tabla(self, tabla: ttk.Treeview, encabezados: List[str], registros: List[Dict[str, str]]) -> None:
        # Ejecuta una llamada a función o método.
        tabla.delete(*tabla.get_children())
        # Asigna un valor o parámetro necesario para el proceso.
        tabla["columns"] = encabezados
        # Recorre una colección elemento por elemento.
        for h in encabezados:
            # Asigna un valor o parámetro necesario para el proceso.
            tabla.heading(h, text=h)
            # Asigna o actualiza el valor de ancho.
            ancho = 120
            # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
            if h in ("#",):
                # Asigna o actualiza el valor de ancho.
                ancho = 45
            # Evalúa una condición alternativa si la condición anterior no se cumplió.
            elif h.lower().startswith("p("):
                # Asigna o actualiza el valor de ancho.
                ancho = 90
            # Evalúa una condición alternativa si la condición anterior no se cumplió.
            elif len(h) > 15:
                # Obtiene la cantidad de elementos para validar o calcular.
                ancho = min(220, max(130, len(h) * 8))
            # Asigna un valor o parámetro necesario para el proceso.
            tabla.column(h, width=ancho, minwidth=40, anchor="center")
        # Recorre una colección elemento por elemento.
        for row in registros:
            # Asigna un valor o parámetro necesario para el proceso.
            tabla.insert("", "end", values=[row.get(h, "") for h in encabezados])

    # Define la función o método _establecer_texto_manual.
    def _establecer_texto_manual(self, contenido: str) -> None:
        # Asigna o actualiza el valor de self.manual_text.configure(state.
        self.manual_text.configure(state="normal")
        # Ejecuta una llamada a función o método.
        self.manual_text.delete("1.0", "end")
        # Ejecuta una llamada a función o método.
        self.manual_text.insert("end", contenido)
        # Asigna o actualiza el valor de self.manual_text.configure(state.
        self.manual_text.configure(state="disabled")

    # Define la función o método _exportar_reporte.
    def _exportar_reporte(self) -> None:
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if self.last_result is None:
            # Muestra un mensaje emergente al usuario.
            messagebox.showinfo("Exportar", "Primero ejecuta un análisis.")
            # Termina la ejecución de la función sin devolver un valor específico.
            return
        # Abre una ventana para seleccionar o guardar archivos.
        ruta = filedialog.asksaveasfilename(
            # Asigna o actualiza el valor de title.
            title="Guardar reporte",
            # Asigna o actualiza el valor de defaultextension.
            defaultextension=".txt",
            # Asigna o actualiza el valor de filetypes.
            filetypes=[("Texto", "*.txt")],
            # Asigna o actualiza el valor de initialfile.
            initialfile="reporte_bayes_ingenuo.txt",
        # Ejecuta una llamada a función o método.
        )
        # Evalúa una condición para decidir si se ejecuta el bloque siguiente.
        if not ruta:
            # Termina la ejecución de la función sin devolver un valor específico.
            return
        # Exporta los resultados del análisis a un archivo de texto.
        exportar_reporte_texto(
            # Asigna o actualiza el valor de ruta.
            ruta=ruta,
            # Asigna o actualiza el valor de title.
            title="Reporte del Clasificador Bayes Ingenuo Manual",
            # Asigna o actualiza el valor de configuration.
            configuration=self.last_result.configuration,
            # Asigna o actualiza el valor de lineas_manuales.
            lineas_manuales=self.last_result.modelo.lineas_resumen_manual(),
            # Asigna o actualiza el valor de metricas.
            metricas=self.last_result.metricas,
            # Asigna o actualiza el valor de prediction_rows.
            prediction_rows=self.last_result.prediction_table,
        # Ejecuta una llamada a función o método.
        )
        # Muestra un mensaje emergente al usuario.
        messagebox.showinfo("Exportar", f"Reporte guardado en:\n{ruta}")

    # Define la función o método _limpiar_resultados.
    def _limpiar_resultados(self) -> None:
        # Asigna o actualiza el valor de self.last_result.
        self.last_result = None
        # Ejecuta una llamada a función o método.
        self.summary_var.set("Ejecuta el análisis para ver métricas.")
        # Ejecuta una llamada a función o método.
        self._llenar_tabla(self.matrix_tree, [], [])
        # Ejecuta una llamada a función o método.
        self._llenar_tabla(self.metrics_tree, [], [])
        # Ejecuta una llamada a función o método.
        self._llenar_tabla(self.pred_tree, [], [])
        # Construye o muestra la matriz de confusión.
        self._mostrar_sin_confusion("Resultados limpiados. Ejecuta un nuevo análisis para reconstruir la matriz de confusión.")
        # Calcula o almacena probabilidades usadas por el clasificador.
        self._establecer_texto_manual("Aquí se mostrarán las probabilidades a priori, conteos, medias, varianzas e intervalos.\n")
        # Ejecuta una llamada a función o método.
        self.status_var.set("Resultados limpiados.")


# Define la función o método iniciar_aplicacion.
def iniciar_aplicacion() -> None:
    # Asigna o actualiza el valor de app.
    app = AplicacionBayes()
    # Ejecuta una llamada a función o método.
    app.mainloop()
