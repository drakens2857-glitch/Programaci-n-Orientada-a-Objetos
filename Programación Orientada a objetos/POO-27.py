import functools
from datetime import datetime

def log_metodos(cls):
    for attr_name in dir(cls):
        attr = getattr(cls, attr_name)
        if callable(attr) and not attr_name.startswith('_'):
            setattr(cls, attr_name, log_calls(attr))
    return cls

def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] Llamando {func.__name__}")
        resultado = func(*args, **kwargs)
        print(f"[{timestamp}] {func.__name__} terminó")
        return resultado
    return wrapper

@log_metodos
class Calculadora:
    def sumar(self, a, b):
        return a + b

    def multiplicar(self, a, b):
        return a * b


calc = Calculadora()
resultado = calc.sumar(5, 3)
