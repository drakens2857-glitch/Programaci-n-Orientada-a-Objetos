class MiMetaclase(type):
    def __new__(cls, name, bases, attrs):
        attrs['info'] = lambda self: f"Soy una instancia de {name}"
        nuevos_attrs = {}
        for key, value in attrs.items():
            if not key.startswith('__'):
                nuevos_attrs[key.upper()] = value
            else:
                nuevos_attrs[key] = value
        return super().__new__(cls, name, bases, nuevos_attrs)

    def __init__(cls, name, bases, attrs):
        super().__init__(name, bases, attrs)
        print(f"Creada la clase: {name}")


class Persona(metaclass=MiMetaclase):
    def __init__(self, nombre):
        self.nombre = nombre

    def saludar(self):
        return f"Hola, soy {self.nombre}"


p = Persona("Ana")
print(p.info())
print(p.SALUDAR())
