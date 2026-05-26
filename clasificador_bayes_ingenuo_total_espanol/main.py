# Importa clases o funciones específicas desde otro módulo del proyecto o de Python.
from codigo.presentacion.ventana_principal import iniciar_aplicacion


# Verifica que este archivo se esté ejecutando directamente y no solo importando.
if __name__ == "__main__":
    # Ejecuta una llamada a función o método.
    iniciar_aplicacion()
