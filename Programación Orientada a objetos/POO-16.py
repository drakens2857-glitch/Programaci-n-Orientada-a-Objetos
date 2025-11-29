class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        return f"Hola, soy {self.nombre}"


p = Persona("Ana", 25)

print(type(p))
print(isinstance(p, Persona))
print(hasattr(p, 'nombre'))
print(hasattr(p, 'altura'))

nombre = getattr(p, 'nombre')
altura = getattr(p, 'altura', 0)

setattr(p, 'altura', 170)
print(p.altura)

print(vars(p))

print([attr for attr in dir(p) if not attr.startswith('_')])
