import time
import functools
from collections import defaultdict

class ProfilerStats:
    def __init__(self):
        self.calls = defaultdict(int)
        self.total_time = defaultdict(float)
        self.avg_time = defaultdict(float)

    def add_call(self, func_name, duration):
        self.calls[func_name] += 1
        self.total_time[func_name] += duration
        self.avg_time[func_name] = self.total_time[func_name] / self.calls[func_name]

    def report(self):
        print("\n=== PROFILING REPORT ===")
        print(f"{'Método':<20} {'Llamadas':<10} {'Tiempo Total':<15} {'Tiempo Promedio':<15}")
        print("-" * 65)
        for func_name in sorted(self.calls.keys()):
            calls = self.calls[func_name]
            total = self.total_time[func_name]
            avg = self.avg_time[func_name]
            print(f"{func_name:<20} {calls:<10} {total:<15.4f} {avg:<15.4f}")


profiler = ProfilerStats()

def profile_method(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        duration = end_time - start_time
        func_name = f"{func.__qualname__}"
        profiler.add_call(func_name, duration)
        return result
    return wrapper

def profile_class(cls):
    for attr_name in dir(cls):
        attr = getattr(cls, attr_name)
        if callable(attr) and not attr_name.startswith('_'):
            setattr(cls, attr_name, profile_method(attr))
    return cls


@profile_class
class CalculadoraCompleja:
    def __init__(self):
        self.cache = {}

    def fibonacci(self, n):
        if n in self.cache:
            return self.cache[n]
        if n <= 1:
            result = n
        else:
            result = self.fibonacci(n-1) + self.fibonacci(n-2)
        self.cache[n] = result
        return result

    def factorial(self, n):
        if n <= 1:
            return 1
        return n * self.factorial(n-1)


calc = CalculadoraCompleja()
for i in range(10):
    calc.fibonacci(i)
    calc.factorial(i)

profiler.report()
