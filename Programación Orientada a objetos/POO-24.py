class ORMMeta(type):
    def __new__(cls, name, bases, attrs):
        campos = {}
        for key, value in attrs.items():
            if isinstance(value, Campo):
                campos[key] = value
                value.nombre = key
        attrs['_campos'] = campos
        attrs['_tabla'] = name.lower()
        return super().__new__(cls, name, bases, attrs)


class Campo:
    def __init__(self, tipo, requerido=True):
        self.tipo = tipo
        self.requerido = requerido
        self.nombre = None

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return obj.__dict__.get(self.nombre)

    def __set__(self, obj, value):
        if self.requerido and value is None:
            raise ValueError(f"{self.nombre} es requerido")
        if value is not None and not isinstance(value, self.tipo):
            raise TypeError(f"{self.nombre} debe ser {self.tipo.__name__}")
        obj.__dict__[self.nombre] = value


class Modelo(metaclass=ORMMeta):
    def save(self):
        campos_valores = {nombre: getattr(self, nombre) for nombre in self._campos}
        print(f"INSERT INTO {self._tabla} {campos_valores}")

    def __repr__(self):
        return f"{self.__class__.__name__}({self.__dict__})"


class Usuario(Modelo):
    nombre = Campo(str)
    email = Campo(str)
    edad = Campo(int, requerido=False)

    def __init__(self, nombre, email, edad=None):
        self.nombre = nombre
        self.email = email
        self.edad = edad


u = Usuario("Ana", "ana@email.com", 25)
print(u)
u.save()
