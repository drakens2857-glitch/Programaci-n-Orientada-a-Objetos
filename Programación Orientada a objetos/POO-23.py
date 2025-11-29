class ValidarAtributos(type):
    def __new__(cls, name, bases, attrs):
        for key, value in attrs.items():
            if hasattr(value, '__annotations__'):
                tipo = list(value.__annotations__.values())[0]
                attrs[key] = CrearDescriptor(tipo)
        return super().__new__(cls, name, bases, attrs)


class CrearDescriptor:
    def __init__(self, tipo):
        self.tipo = tipo
        self.nombre = None

    def __set_name__(self, owner, name):
        self.nombre = f"_{name}"

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.nombre, None)

    def __set__(self, obj, value):
        if not isinstance(value, self.tipo):
            raise TypeError(f"Debe ser {self.tipo.__name__}")
        setattr(obj, self.nombre, value)


class Usuario(metaclass=ValidarAtributos):
    def __init__(self, nombre: str, edad: int):
        self.nombre = nombre
        self.edad = edad


u = Usuario("Ana", 25)
print(u.nombre)
