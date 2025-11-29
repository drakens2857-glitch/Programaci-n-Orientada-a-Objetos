class ErrorSaldoInsuficiente(Exception):
    def __init__(self, saldo_actual, cantidad_solicitada):
        self.saldo_actual = saldo_actual
        self.cantidad_solicitada = cantidad_solicitada
        mensaje = f"Saldo insuficiente: tienes ${saldo_actual}, necesitas ${cantidad_solicitada}"
        super().__init__(mensaje)


class CuentaBancaria:
    def __init__(self, saldo_inicial=0):
        self._saldo = saldo_inicial

    @property
    def saldo(self):
        return self._saldo

    def retirar(self, cantidad):
        if cantidad > self._saldo:
            raise ErrorSaldoInsuficiente(self._saldo, cantidad)
        self._saldo -= cantidad
        return self._saldo


cuenta = CuentaBancaria(100)
print("Saldo inicial:", cuenta.saldo)

try:
    cuenta.retirar(150)
except ErrorSaldoInsuficiente as e:
    print(e)

print("Saldo final:", cuenta.saldo)

