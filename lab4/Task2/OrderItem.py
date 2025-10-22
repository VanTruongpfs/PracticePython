from lab4.Task2.Product import Product


class OrderItem:
    def __init__(self,quantity, p:Product):
        self.__quantity = quantity
        self.__p = p
    def getQuantity(self):
        return self.__quantity
    def getProduct(self):
        return self.__p
