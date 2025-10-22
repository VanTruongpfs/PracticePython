from typing import override


class Employee:
    def __init__(self, id, name, birthday, salaryRate):
        self.__id = id
        self.__name = name
        self.__birthday = birthday
        self.__salaryRate = salaryRate
    def getId(self):
        return self.__id
    def getName(self):
        return self.__name
    def getBirthday(self):
        return self.__birthday
    def getSalaryRate(self):
        return self.__salaryRate
    @override
    def __repr__(self):
        return f"Employee(id={self.__id}, name='{self.__name}', birthday={self.__birthday}, salary_rate={self.__salaryRate} )"+"\n"