class Perro:
    def __init__(self, nombre, energia=100):
        self.nombre = nombre
        self.energia = energia
    def ladrar(self):
        print(f"{self.nombre}: ¡Guau guau!")
        self.energia -= 5 
    def dormir(self):
        print(f"{self.nombre} está durmiendo...")
        self.energia = 100 
    def mostrar_estado(self):
        print(f"{self.nombre} tiene {self.energia}% de energía")

mi_perro = Perro("Rex")
mi_perro.mostrar_estado()
mi_perro.ladrar()
mi_perro.ladrar()
mi_perro.mostrar_estado()
mi_perro.dormir()
mi_perro.mostrar_estado()