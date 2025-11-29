def validar_integridad(cls):
    def validar_estado(self):
        errores = []
        if hasattr(self.__class__, '_required_attrs'):
            for attr in self.__class__._required_attrs:
                if not hasattr(self, attr):
                    errores.append(f"Atributo requerido faltante: {attr}")
        if hasattr(self.__class__, '_invariants'):
            for nombre, condicion in self.__class__._invariants.items():
                try:
                    if not condicion(self):
                        errores.append(f"Invariante violada: {nombre}")
                except Exception as e:
                    errores.append(f"Error evaluando invariante {nombre}: {e}")
        if errores:
            raise ValueError(f"Objeto inválido: {'; '.join(errores)}")
        return True

    cls.validar_estado = validar_estado
    original_setattr = cls.__setattr__
    def nuevo_setattr(self, name, value):
        original_setattr(self, name, value)
        if hasattr(self, '_initialized'):
            self.validar_estado()
    cls.__setattr__ = nuevo_setattr
    original_init = cls.__init__
    def nuevo_init(self, *args, **kwargs):
        original_init(self, *args, **kwargs)
        self._initialized = True
        self.validar_estado()
    cls.__init__ = nuevo_init
    return cls


@validar_integridad
class CuentaBancaria:
    _required_attrs = ['numero', 'saldo', 'titular']
    _invariants = {
        'saldo_no_negativo': lambda self: self.saldo >= 0,
        'numero_valido': lambda self: len(str(self.numero)) >= 3,
        'titular_no_vacio': lambda self: len(self.titular.strip()) > 0
    }

    def __init__(self, numero, titular, saldo=0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    def retirar(self, cantidad):
        self.saldo -= cantidad


cuenta = CuentaBancaria("12345", "Ana García", 1000)
print("Cuenta válida creada")
try:
    cuenta.retirar(1500)
except ValueError as e:
    print(f"Error: {e}")
