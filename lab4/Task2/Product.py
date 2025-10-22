class Product:
    def __init__(self, pid, name, category, price):
        self.__pid = pid
        self.__name = name
        self.__category = category
        self.__price = price
    def getPid(self):
        return self.__pid
    def getName(self):
        return self.__name
    def getCategory(self):
        return self.__category
    def getPrice(self):
        return self.__price
    def setPrice(self, price):
        self.__price = price
    def __repr__(self):
        return "Id: "+ str(self.__pid) + "\tName: " + str(self.__name) + "\tPrice: " + str(self.__price)+" | "