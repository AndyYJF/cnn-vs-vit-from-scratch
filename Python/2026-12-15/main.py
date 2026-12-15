class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        s = self.length * self.width
        return s

    def perimeter(self):
        c = 2 * (self.length + self.width)
        return c

    def scale(self,k):
        self.length *= k
        self.width *= k

r = Rectangle(3, 4)

print(r.area())
print(r.perimeter())

r.scale(2)

print(r.area())
print(r.perimeter())