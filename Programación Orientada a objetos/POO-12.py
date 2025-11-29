class ConfiguracionApp:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.configurado = False
        return cls._instancia

    def configurar(self, tema="claro"):
        self.tema = tema
        self.configurado = True


config1 = ConfiguracionApp()
config2 = ConfiguracionApp()

print(config1 is config2)  
config1.configurar("oscuro")
print(config2.tema) 
