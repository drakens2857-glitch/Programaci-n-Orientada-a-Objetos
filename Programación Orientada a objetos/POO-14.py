class Publicador:
    def __init__(self):
        self._observadores = []

    def agregar_observador(self, observador):
        self._observadores.append(observador)

    def notificar(self, mensaje):
        for obs in self._observadores:
            obs.actualizar(mensaje)


class Suscriptor:
    def __init__(self, nombre):
        self.nombre = nombre

    def actualizar(self, mensaje):
        print(f"{self.nombre} recibió: {mensaje}")


canal = Publicador()
usuario1 = Suscriptor("Ana")
usuario2 = Suscriptor("Luis")

canal.agregar_observador(usuario1)
canal.agregar_observador(usuario2)

canal.notificar("¡Nuevo video disponible!")
