from typing import override

from lab3.Task3.Chapter import Chapter
from lab3.Task3.Publication import Publication


class Reference(Publication):
    def __init__(self, title, numberOfPages, yearOfPublication, author, price, field,chapter: Chapter):
        super().__init__(title, numberOfPages, yearOfPublication, author, price)
        self.__field = field
        self.__chapter = chapter
    def getField(self):
        return self.__field
    def getChapters(self):
        return self.__chapter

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
    def getPagesOfChapter(self):
        return self.__chapter.getNumberOfPages()
    @override
    def __repr__(self):
        return (super().__repr__() +
                f"Field: {self.__field}\n"
                f"Chapters: {self.__chapter}\n")
