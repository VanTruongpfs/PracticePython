class Customer:
    def __init__(self, cid, name, tier):
        self.__cid = cid
        self.__name = name
        self.__tier = tier
    def getCid(self):
        return self.__cid
    def getName(self):
        return self.__name
    def getTier(self):
        return self.__tier
