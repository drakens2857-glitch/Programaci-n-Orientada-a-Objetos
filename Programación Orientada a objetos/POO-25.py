def agregar_metodo(cls):
    def nuevo_metodo(self):
        return f"Método agregado a {self.__class__.__name__}"
    cls.metodo_extra = nuevo_metodo
    return cls


@agregar_metodo
class MiClase:
    def __init__(self, valor):
        self.valor = valor


obj = MiClase(42)
print(obj.metodo_extra())
