class ConexionDB:
    def __init__(self, nombre_db):
        self.nombre_db = nombre_db
        self.conectado = False

    def __enter__(self):
        print(f"Conectando a {self.nombre_db}...")
        self.conectado = True
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Desconectando de {self.nombre_db}...")
        self.conectado = False
        return False  # No suprimir excepciones

    def consultar(self, sql):
        if self.conectado:
            print(f"Ejecutando: {sql}")
        else:
            print("Error: No hay conexión")


with ConexionDB("mi_base") as db:
    db.consultar("SELECT * FROM usuarios")
