class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

class Auto(Vehiculo):
    def tipo(self):
        return "Automóvil"

class Moto(Vehiculo):
    def tipo(self):
        return "Motocicleta"

class FabricaVehiculos:
    @staticmethod
    def crear(tipo_vehiculo, marca):
        if tipo_vehiculo == "auto":
            return Auto(marca)
        elif tipo_vehiculo == "moto":
            return Moto(marca)
        else:
            raise ValueError("Tipo no válido")


vehiculo = FabricaVehiculos.crear("auto", "Toyota")
print(vehiculo.tipo())
