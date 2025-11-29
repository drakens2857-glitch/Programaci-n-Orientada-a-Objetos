def inmutable(cls):
    original_init = cls.__init__
    original_setattr = cls.__setattr__
    def nuevo_init(self, *args, **kwargs):
        original_init(self, *args, **kwargs)
        self._inmutable = True
    def nuevo_setattr(self, name, value):
        if hasattr(self, '_inmutable') and self._inmutable:
            raise AttributeError(f"No se puede modificar {name} en objeto inmutable")
        original_setattr(self, name, value)
    cls.__init__ = nuevo_init
    cls.__setattr__ = nuevo_setattr
    return cls

@inmutable
class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y


p = Punto(1, 2)
print(p.x, p.y)
