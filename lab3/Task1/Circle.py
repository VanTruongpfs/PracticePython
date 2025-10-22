import math

from lab3.Task1.Point import Point
from lab3.Task1.Shape import Shape

class Circle(Shape):
    def __init__(self, point, radius):
        super().__init__(point)
        self.__radius = radius
        # 4
    def area(self):
        return self.__radius**2 * math.pi
    # 3
    def perimeter(self):
        return 2*math.pi*self.__radius
    # 2
    def __lt__(self, other):
        return self.area() < other.area()

    def __le__(self, other):
        return self.area() <= other.area()

    def __gt__(self, other):
        return self.area() > other.area()

    def __ge__(self, other):
        return self.area() >= other.area()

    def __eq__(self, other):
        return self.area() == other.area()
    # 6
    def inside(self, p):
        distance = math.sqrt((self._point.x - p.x)**2 + (self._point.y - p.y)**2)
        if  distance <= self.__radius:
            return True
        return False
p1 = Point(3, 4)
r1 = Circle(p1, 4)
p = Point(3, 4)
# test 3
print(r1.area())
# test 4
print(r1.perimeter())
# test 5
print(r1.inside(p))
# test 6
print(r1.distanceToO())
