import inspect
import pprint

class Usuario:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self._secreto = "información privada"

    def saludar(self):
        return f"Hola, soy {self.nombre}"


def inspeccionar_objeto(obj):
    print("=== INSPECCIÓN DE OBJETO ===")
    print(f"Tipo: {type(obj)}")
    print(f"ID en memoria: {id(obj)}")
    print(f"Módulo: {obj.__class__.__module__}")
    print("\n--- Atributos ---")
    for attr in dir(obj):
        if not attr.startswith('__'):
            valor = getattr(obj, attr)
            tipo = type(valor).__name__
            print(f" {attr}: {valor} ({tipo})")
    print("\n--- Métodos ---")
    for nombre, metodo in inspect.getmembers(obj, predicate=inspect.ismethod):
        if not nombre.startswith('_'):
            sig = inspect.signature(metodo)
            print(f" {nombre}{sig}")
    print("\n--- Diccionario interno ---")
    pprint.pprint(vars(obj))


u = Usuario("Ana", 25)
inspeccionar_objeto(u)
