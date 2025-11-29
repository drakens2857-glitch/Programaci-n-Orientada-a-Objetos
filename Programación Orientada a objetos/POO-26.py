def validar_atributos(**validaciones):
    def decorador(cls):
        original_init = cls.__init__
        def nuevo_init(self, *args, **kwargs):
            original_init(self, *args, **kwargs)
            for attr, validador in validaciones.items():
                if hasattr(self, attr):
                    valor = getattr(self, attr)
                    if not validador(valor):
                        raise ValueError(f"Validación falló para {attr}: {valor}")
        cls.__init__ = nuevo_init
        return cls
    return decorador


@validar_atributos(
    edad=lambda x: 0 <= x <= 150,
    nombre=lambda x: len(x) > 0
)
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad


p = Persona("Ana", 25)
p2 = Persona("", 25)
