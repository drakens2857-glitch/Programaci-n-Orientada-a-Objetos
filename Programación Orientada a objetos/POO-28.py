def cacheable_class(cls):
    cls._cache = {}
    original_new = cls.__new__
    def cached_new(cls, *args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cls._cache:
            if original_new is object.__new__:
                instance = original_new(cls)
            else:
                instance = original_new(cls, *args, **kwargs)
            cls._cache[key] = instance
        return cls._cache[key]
    cls.__new__ = cached_new
    return cls

@cacheable_class
class ExpensiveObject:
    def __init__(self, data):
        print(f"Creando objeto costoso con {data}")
        self.data = data
        self.processed = self._process_data()

    def _process_data(self):
        return f"Procesado: {self.data}"


obj1 = ExpensiveObject("datos1")
obj2 = ExpensiveObject("datos1")
print(obj1 is obj2)
