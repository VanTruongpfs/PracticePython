from abc import abstractmethod
from typing import override


class Publication:
    def __init__(self, title, numberOfPages, yearOfPublication, author, price):
        self._title = title
        self._numberOfPages = numberOfPages
        self._yearOfPublication = yearOfPublication
        self._author = author
        self._price = price
    @abstractmethod
    def isMagazine(self):
        pass
    def getTitle(self):
        return self._title
    def getNumberOfPages(self):
        return self._numberOfPages
    def getYearOfPublication(self):
        return self._yearOfPublication
    def getAuthor(self):
        return self._author
    def getPrice(self):
        return self._price
    @override
    def __repr__(self):
        return (f"Title: {self._title}\n"
                f"Author: {self._author}\n"
                f"Year of Publication: {self._yearOfPublication}\n"
                f"Price: {self._price}\n"
                f"Number of Pages: {self._numberOfPages}\n")
