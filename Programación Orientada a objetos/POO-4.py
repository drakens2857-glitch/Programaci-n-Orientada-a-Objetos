class Perro:
    def __init__(self):
        self.nombre = "Sin nombre" 
        self.edad = 0 
        self.color = "marrón" 
        self.energia = 100 

mi_perro = Perro()
print("Nombre:", mi_perro.nombre)
print("Edad:", mi_perro.edad)
print("Color:", mi_perro.color)
print("Energía:", mi_perro.energia)

mi_perro.nombre = "Firulais"
mi_perro.edad = 3
mi_perro.color = "dorado"
print("Ahora se llama:", mi_perro.nombre)
print("Y tiene", mi_perro.edad, "años")