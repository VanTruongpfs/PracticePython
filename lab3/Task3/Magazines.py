from typing import override

from lab3.Task3.Publication import Publication


class Magazines(Publication):
    def __init__(self,title, numberOfPages, yearOfPublication, author, price, name):
        super().__init__(title, numberOfPages, yearOfPublication, author, price)
        self.__name = name
    def isMagazine(self):
        return True
    def getTitle(self):
        return self._title
    def getNumberOfPages(self):
        return self._numberOfPages
    def getAuthor(self):
        return self._author
    def getYearOfPublication(self):
        return self._yearOfPublication
    def getPrice(self):
        return self._price
    def getName(self):
        return self.__name

    @override
    def __repr__(self):
        return super().__repr__() + f"Name: {self.__name}\n"

