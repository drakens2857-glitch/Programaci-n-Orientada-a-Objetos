class Rango:
    def __init__(self, minimo, maximo):
        self.minimo = minimo
        self.maximo = maximo
        self.nombre = None

    def __set_name__(self, owner, name):
        self.nombre = name

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return obj.__dict__.get(self.nombre, 0)

    def __set__(self, obj, value):
        if not (self.minimo <= value <= self.maximo):
            raise ValueError(f"{self.nombre} debe estar entre {self.minimo} y {self.maximo}")
        obj.__dict__[self.nombre] = value


class Producto:
    precio = Rango(0, 10000)
    descuento = Rango(0, 100)

    def __init__(self, nombre, precio, descuento=0):
        self.nombre = nombre
        self.precio = precio
        self.descuento = descuento

    @property
    def precio_final(self):
        return self.precio * (1 - self.descuento / 100)


p = Producto("Laptop", 1000, 10)
print(f"Precio final: ${p.precio_final}")
# p.descuento = 150
