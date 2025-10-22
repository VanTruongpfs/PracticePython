from lab3.Task3.Chapter import Chapter
from lab3.Task3.Magazines import Magazines
from lab3.Task3.Reference import Reference


class BookStore:
    def __init__(self, publications):
        self.__publications = publications
    def addBook(self, book):
        self.__publications.append(book)
        return True
    # 1
    def typeOfPublication(self):
        type=""
        for pub in self.__publications:
            if pub.isMagazine():
                type+= str(pub.getTitle())+": Magazines\n"
            else:
                type+= str(pub.getTitle())+": Reference\n"
        return type
    # 2
    def isMagazineTenYearAgo(self):
        list=[]
        for pub in self.__publications:
            if pub.isMagazine() and (2024-pub.getYearOfPublication())>=10:
                list.append(pub)
        return list
    # 3
    def isSameAuthorAndType(self, pub1, pub2):
        if pub1.getAuthor() == pub2.getAuthor() and pub1.isMagazine() and pub2.isMagazine():
            return True
        else:
            return False
    # 4
    def totalCost(self):
        total=0
        for pub in self.__publications:
            total+=pub.getPrice()
        return total
    # 5
    def referenceMostPages(self):
        listReference=[]
        mostPages=0
        for pub in self.__publications:
            if isinstance(pub, Reference):
               if mostPages<pub.getPagesOfChapter():
                   mostPages=pub.getPagesOfChapter()
        for pub in self.__publications:
            if isinstance(pub, Reference):
                if pub.getPagesOfChapter()==mostPages:
                    listReference.append(pub)
        return listReference
    # 6
    def checkMagazines(self, nameOfMagazine):
        for pub in self.__publications:
            if isinstance(pub, Magazines):
                return True if pub.getName()==nameOfMagazine else False
    # 7
    def checkMagazinesByYear(self, year):
        listMagazines=[]
        for pub in self.__publications:
            if isinstance(pub, Magazines):
                if pub.getYearOfPublication()==year:
                    listMagazines.append(pub)
        return listMagazines
bookStore = BookStore(publications=[])

ebook1 = Magazines("The Great Gatsby", 218, 1925, "F. Scott Fitzgerald", 10.99, "EBook1")
ebook2 = Magazines("1984", 328, 1949, "George Orwell", 9.99, "EBook2")
ebook3 = Magazines("To Kill a Mockingbird", 281, 1960, "Harper Lee", 12.99, "EBook3")

reference1 = Reference("Introduction to Programming", 350, 2020, "John Doe", 29.99, "Computer Science", Chapter("1",100))
reference2 = Reference("Advanced Physics", 450, 2018, "Jane Smith", 45.50, "Physics", Chapter("Z", 19))
reference3 = Reference("Modern Art History", 500, 2015, "Mary Johnson", 39.99, "Art", Chapter("A", 30))
bookStore.addBook(ebook1)
bookStore.addBook(ebook2)
bookStore.addBook(ebook3)
bookStore.addBook(reference1)
bookStore.addBook(reference2)
bookStore.addBook(reference3)
# test1
print(bookStore.typeOfPublication())
# test2
print("The Magazines was published 10 years ago: \n"+str(bookStore.isMagazineTenYearAgo()))
# test3
print(bookStore.isSameAuthorAndType(ebook1, ebook1))
print(bookStore.isSameAuthorAndType(ebook1, ebook2))
# test 4
print("Total cost of all publication: "+str(bookStore.totalCost()))
# test 5
print("Chapter containing the most pages: "+str(bookStore.referenceMostPages()))
# test 6
nameOfMagazine = "EBook1"
print(bookStore.checkMagazines(nameOfMagazine))
# test 7
print(bookStore.checkMagazinesByYear(1960))