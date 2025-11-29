REGISTRY = {}

def registrar(nombre=None):
    def decorador(cls):
        key = nombre or cls.__name__
        REGISTRY[key] = cls
        cls._registry_name = key
        return cls
    return decorador

def crear_desde_registro(nombre, *args, **kwargs):
    if nombre not in REGISTRY:
        raise ValueError(f"Clase {nombre} no registrada")
    return REGISTRY[nombre](*args, **kwargs)

@registrar("usuario")
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

@registrar("producto")
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio


u = crear_desde_registro("usuario", "Ana")
p = crear_desde_registro("producto", "Laptop", 1000)
print(f"Clases registradas: {list(REGISTRY.keys())}")
