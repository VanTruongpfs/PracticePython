
class Faculty:
    def __init__(self, facultyName , address, lecturerList):
        self.__facultyName = facultyName
        self.__address = address
        self.__lecturerList = lecturerList
    def getFacultyName(self):
        return self.__facultyName
    def getAddress(self):
        return self.__address
    def getLecturerList(self):
        return self.__lecturerList
    # 2
    def findLecturerTeachMostCredits(self):
        list =[]
        for lecturer in self.__lecturerList:
            list.append(lecturer.sumCredits())
        maxCredit = max(list)
        result = [lecturer for lecturer in self.__lecturerList if lecturer.sumCredits() == maxCredit]
        return result
    # 3
    def statisticalSubjectByType(self):
        dict={}
        for lecturer in self.__lecturerList:
            for subject in lecturer.getSubjectList():
                if subject.getType() not in dict:
                    dict[subject.getType()] = [subject.getSubjectName()]
                else:
                    dict[subject.getType()].append(subject.getSubjectName())
        return dict
    # 4
    def findSubject(self, lecturerName,type):
        list=[]
        for lecturer in self.__lecturerList:
            if lecturer.getName() == lecturerName:
                list = [ subject for subject in lecturer.getSubjectList() if subject.getType() == type]
        return list

