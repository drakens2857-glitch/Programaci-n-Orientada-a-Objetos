class CuentaBanco:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.__saldo = saldo_inicial

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"Depositaste ${cantidad}. Nuevo saldo: ${self.__saldo}")
        else:
            print("Error: No puedes depositar cantidad negativa o cero")

    def retirar(self, cantidad):
        if cantidad > self.__saldo:
            print("Error: No tienes suficiente saldo")
        elif cantidad > 0:
            self.__saldo -= cantidad
            print(f"Retiraste ${cantidad}. Nuevo saldo: ${self.__saldo}")
        else:
            print("Error: Cantidad inválida")

    def consultar_saldo(self):
        return self.__saldo


mi_cuenta = CuentaBanco("Juan", 100)
print(f"Cuenta de: {mi_cuenta.titular}")
mi_cuenta.depositar(50)
mi_cuenta.retirar(30)
print(f"Saldo actual: ${mi_cuenta.consultar_saldo()}")
