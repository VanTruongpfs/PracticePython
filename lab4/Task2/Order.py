from lab4.Task2.Customer import Customer


class Order:
    def __init__(self, oid, status, orderDate, deliveryDate, customer: Customer, oderItems: list):
        self.__oid = oid
        self.__status = status
        self.__orderDate = orderDate
        self.__deliveryDate = deliveryDate
        self.__customer = customer
        self.__oderItems = oderItems
    def getOid(self):
        return self.__oid
    def getStatus(self):
        return self.__status
    def getOrderDate(self):
        return self.__orderDate
    def getDeliveryDate(self):
        return self.__deliveryDate
    def getCustomer(self):
        return self.__customer
    def getOrderItems(self):
        return self.__oderItems