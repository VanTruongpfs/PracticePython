class Manager:
    def __init__(self, orders):
        self.__orders = orders
    def getOrders(self):
        return self.__orders
    # 1
    def getProductByCategoryAPrice(self, category, price):
        list=[]
        for order in self.__orders:
            for orderItem in order.getOrderItems():
                if orderItem.getProduct().getCategory() == category and orderItem.getProduct().getPrice() > price:
                    list.append(orderItem.getProduct())
        return list
    def getProductByCategoryToDecrese(self, price):
        list=[]
        for order in self.__orders: