class Producto:
    def __init__(self, nombre, precio, stock=0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def __str__(self):
        return f"{self.nombre} - ${self.precio}"

    def __repr__(self):
        return f"Producto('{self.nombre}', {self.precio}, {self.stock})"

    def __eq__(self, other):
        if isinstance(other, Producto):
            return self.nombre == other.nombre
        return False

    def __lt__(self, other):
        return self.precio < other.precio

    def __len__(self):
        return self.stock

    def __add__(self, cantidad):
        return Producto(self.nombre, self.precio, self.stock + cantidad)


p1 = Producto("Libro", 15, 10)
p2 = Producto("Cuaderno", 8, 5)

print(p1)
print(len(p1))
print(p1 == p2)
print(sorted([p1, p2]))
p3 = p1 + 5
print(p3.stock)
