class ValidarTipo:
    def __init__(self, tipo_esperado):
        self.tipo_esperado = tipo_esperado
        self.nombre = None

    def __set_name__(self, owner, name):
        self.nombre = name

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return obj.__dict__[self.nombre]

    def __set__(self, obj, value):
        if not isinstance(value, self.tipo_esperado):
            raise TypeError(f"{self.nombre} debe ser {self.tipo_esperado.__name__}")
        obj.__dict__[self.nombre] = value


class Persona:
    nombre = ValidarTipo(str)
    edad = ValidarTipo(int)

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad


p = Persona("Ana", 25)
print(p.nombre)
# p.edad = "treinta"
