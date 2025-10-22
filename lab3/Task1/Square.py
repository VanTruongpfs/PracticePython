from lab3.Task1.Point import Point
from lab3.Task1.Shape import Shape
class Square(Shape):
    def __init__(self, point, side):
        super().__init__(point)
        self.__side = side
    # 4
    def area(self):
        return self.__side * self.__side
    # 3
    def perimeter(self):
        return self.__side*4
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
        if self._point.x <= p.x <= self._point.x + self.__side and self._point.y <= p.y <= self._point.y + self.__side:
            return True
        return False

# --- Test ---
p1 = Point(0, 0)
r = Square(p1, 10)
p = Point(1, 1)
# test 3
print(r.perimeter())
# test 4
print(r.area())
# test 5
print(r.distanceToO())
# test 6
print(r.inside(p))