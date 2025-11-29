import json

def json_serializable(cls):
    def to_json(self):
        return json.dumps(self.__dict__)
    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        return cls(**data)
    cls.to_json = to_json
    cls.from_json = from_json
    return cls

@json_serializable
class Persona:
    def __init__(self, nombre, edad, email):
        self.nombre = nombre
        self.edad = edad
        self.email = email


p = Persona("Ana", 25, "ana@email.com")
json_data = p.to_json()
print(json_data)
p2 = Persona.from_json(json_data)
print(p2.nombre)
