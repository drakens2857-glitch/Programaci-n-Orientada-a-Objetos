class Cache:
    def __init__(self, func):
        self.func = func
        self.nombre = None
        self.cache = {}

    def __set_name__(self, owner, name):
        self.nombre = name

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        obj_id = id(obj)
        if obj_id not in self.cache:
            self.cache[obj_id] = self.func(obj)
        return self.cache[obj_id]


class Circulo:
    def __init__(self, radio):
        self.radio = radio

    @Cache
    def area(self):
        print("Calculando área...")
        return 3.14159 * self.radio ** 2

    @Cache
    def perimetro(self):
        print("Calculando perímetro...")
        return 2 * 3.14159 * self.radio


c = Circulo(5)
print(c.area)
print(c.area)
print(c.perimetro)
