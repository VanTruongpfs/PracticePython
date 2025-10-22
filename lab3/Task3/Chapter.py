class Chapter:
    def __init__(self, title, numberOfPages):
        self.__title = title
        self.__numberOfPages = numberOfPages
    def getTitle(self):
        return self.__title
    def getNumberOfPages(self):
        return self.__numberOfPages
    def __repr__(self):
        return  f"Title: {self.getTitle()}\n NumberOfPages: {self.getNumberOfPages()}\n"