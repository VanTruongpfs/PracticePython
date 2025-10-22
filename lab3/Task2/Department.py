from lab3.Task2.Employee import Employee


class Department:
    def __init__(self, name, employees):
        self.__name = name
        self.__employees = employees
    # 1
    def countEmployees(self, year):
        count = 0
        for employee in self.__employees:
            if employee.getBirthday() == year:
                count+=1
        return count

    def getEmployees(self):
        return self.__employees
    def addEmployee(self,employee):
        self.__employees.append(employee)
    # 2
    def findOldestEmployee(self):
        oldest = self.__employees[0].getBirthday()
        oldestEmployees =[]
        for employee in self.__employees:
            if employee.getBirthday() < oldest:
                oldest = employee.getBirthday()
        for employee in self.__employees:
            if employee.getBirthday() == oldest:
                oldestEmployees.append(employee)
        return oldestEmployees
    # 3
    def statByBirthYear(self):
        dict = {}
        for employee in self.__employees:
            listEmployees = []
            if not dict.__contains__(employee.getBirthday()):
                listEmployees = [employee.getId()]
                dict.update({employee.getBirthday(): listEmployees})
            else:
                dict.get(employee.getBirthday()).append(employee.getId())
        return dict
department = Department("IT", employees=[])
department.addEmployee(Employee("111","Le Van Truong", 2005, 121212.2 ))
department.addEmployee(Employee("221","Le Van Marco", 2007, 121212.2 ))
department.addEmployee(Employee("333","Le Van T", 2007, 121212.2 ))
year = 2005
# test 1
print("Total employees born in "+str(year)+": " +str(department.countEmployees(year)))
# test 2
print("Oldest employee: "+ str(department.findOldestEmployee()))
# test 3
print("a statistic on the number of employees by birth year: "+str(department.statByBirthYear()))