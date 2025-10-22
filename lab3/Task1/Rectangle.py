from lab3.Task1.Point import Point
from lab3.Task1.Shape import Shape

class Rectangle(Shape):
    def __init__(self, point, width, height):
        super().__init__(point)
        self.__width = width
        self.__height = height
    # 4
    def area(self):
        return self.__width * self.__height
    # 3
    def perimeter(self):
        return (self.__width + self.__height) * 2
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
        if self._point.x <= p.x <= self._point.x + self.__width and self._point.y <= p.y <= self._point.y + self.__height:
            return True
        return False


# --- Test ---
p1 = Point(0, 0)
r = Rectangle(p1, 10, 10)
p = Point(1, 1)
# test 3
print(r.perimeter())
# test 4
print(r.area())
# test 5
print(r.distanceToO())
# test 6
print(r.inside(p))