class Lecturer:
    def __init__(self, name, birthYear, subjectList):
        self.__name = name
        self.__birthYear = birthYear
        self.__subjectList = subjectList
    def getName(self):
        return self.__name
    def getBirthYear(self):
        return self.__birthYear
    def getSubjectList(self):
        return self.__subjectList
    # 1
    def countSubject(self, type):
        count = 0
        for subject in self.__subjectList:
            if subject.getType() == type:
                count += 1
        return count
    def sumCredits(self):
        count = 0
        for subject in self.__subjectList:
            count += subject.getCredit()
        return count
    def __repr__(self):
        return "name: "+str(self.__name) + "\nbirthYear: " + str(self.__birthYear) + "\nsubjectList: " + str(self.__subjectList)