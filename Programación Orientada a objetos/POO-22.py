class SingletonMeta(type):
    _instances = {}
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class DatabaseConnection(metaclass=SingletonMeta):
    def __init__(self, host="localhost"):
        self.host = host
        self.connected = False

    def connect(self):
        if not self.connected:
            print(f"Conectando a {self.host}...")
            self.connected = True
        else:
            print("Ya estoy conectado")


db1 = DatabaseConnection("servidor1")
db2 = DatabaseConnection("servidor2")
print(db1 is db2)
db1.connect()
db2.connect()
