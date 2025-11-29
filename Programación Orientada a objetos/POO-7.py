class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def dormir(self):
        print(f"{self.nombre} está durmiendo")
    def comer(self):
        print(f"{self.nombre} está comiendo")

class Perro(Animal):
    def ladrar(self):
        print(f"{self.nombre}: ¡Guau guau!")
    def jugar(self):
        print(f"{self.nombre} está jugando con una pelota")

mi_perro = Perro("Buddy", 3)
mi_perro.dormir() 
mi_perro.comer() 
mi_perro.ladrar() 
mi_perro.jugar() 
print(f"Mi perro se llama {mi_perro.nombre} y tiene {mi_perro.edad} años")