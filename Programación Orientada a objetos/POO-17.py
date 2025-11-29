import math

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector(x={self.x}, y={self.y})"

    def __format__(self, format_spec):
        if format_spec == 'polar':
            r = abs(self)
            theta = math.atan2(self.y, self.x)
            return f"({r:.2f}, {math.degrees(theta):.1f}°)"
        return str(self)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):
        return abs(self) < abs(other)

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __abs__(self):
        return math.sqrt(self.x**2 + self.y**2)

    def __bool__(self):
        return bool(abs(self))


v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(v1)
print(repr(v1))
print(format(v1, 'polar'))
print(v1 == v2)
print(v1 + v2)
print(v1 - v2)
print(v1 * 3)
print(abs(v1))
print(bool(v1))
