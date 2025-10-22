class Subject:
    def __init__(self, id, subjectName, credit, type):
        self.__id = id
        self.__subjectName = subjectName
        self.__credit = credit
        self.__type = type
    def getId(self):
        return self.__id
    def getSubjectName(self):
        return self.__subjectName
    def getCredit(self):
        return self.__credit
    def getType(self):
        return self.__type
    def __repr__(self):
        return "SubjectId: "+ str(self.__id) + "\tSubjectName: " + str(self.getSubjectName()) + "\tCredit: " + str(self.getCredit())

