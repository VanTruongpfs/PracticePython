import math
from abc import abstractmethod

from lab3.Task1.Point import Point


class Shape:
    def __init__(self, point:Point):
        self._point = point
    # 4
    @abstractmethod
    def _area(self):
        pass
    # 3
    @abstractmethod
    def _perimeter(self):
        pass
    # 6
    @abstractmethod
    def _inside(self, p):
        pass
    # 5
    def distanceToO(self):
        return  math.sqrt(self._point.x**2 + self._point.y**2)

