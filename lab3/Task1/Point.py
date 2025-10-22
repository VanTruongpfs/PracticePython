import math
class Point:
    def __init__(self, x, y):
        self.__x = x
        self.__y = y
    # 1
    def __add__(self, other):
        return Point(self.__x + other.__x, self.__y + other.__y)
    def __sub__(self, other):
        return Point(self.__x - other.__x, self.__y - other.__y)
    def __mul__(self, other):
        return Point(self.__x * other.__x, self.__y * other.__y)
    def __truediv__(self, other):
        return Point(self.__x / other.__x, self.__y / other.__y)
    def __eq__(self, other):
        return self.__x == other.__x and self.__y == other.__y
    def __lt__(self, other):
        return self.__x < other.__x and self.__y < other.__y
    def __le__(self, other):
        return self.__x <= other.__x and self.__y <= other.__y
    def __ge__(self, other):
        return self.__x >= other.__x and self.__y >= other.__y
    def __gt__(self, other):
        return self.__x > other.__x and self.__y > other.__y
    # 5
    def distanceToO(self):
        return math.sqrt(self.__x**2 + self.__y**2)
    @property
    def x(self):
        return self.__x

    @property
    def y(self):
        return self.__y