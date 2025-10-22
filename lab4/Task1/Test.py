from lab4.Task1.GiangVien import Lecturer
from lab4.Task1.Khoa import Faculty
from lab4.Task1.MonHoc import Subject

ltnc = Subject("IT001", "Lập trình nâng cao", 3, "Tiên quyết")
ctdl = Subject("IT002", "Cấu trúc dữ liệu và Giải thuật", 3, "Tiên quyết")
hdh = Subject("IT003", "Hệ điều hành", 3, "Không tiên quyết")
mmt = Subject("IT004", "Mạng máy tính", 4, "Không tiên quyết")
csdl = Subject("IT005", "Cơ sở dữ liệu", 3, "Tiên quyết")

lecturer1 = Lecturer("Nguyễn Thị Phương Trâm", 1980, [ltnc, ctdl])
lecturer2 = Lecturer("Trần Thị B", 1985, [hdh, mmt])
lecturer3 = Lecturer("Lê Văn C", 1990, [csdl])

faculty = Faculty("Khoa CNTT", "RD", [lecturer1, lecturer2, lecturer3])

# 1
print(lecturer1.countSubject("Tiên quyết"))
print("=============================================")
# 2
print("Lecturer teach the most credits: \n"+ str(faculty.findLecturerTeachMostCredits()))
print("=============================================")
# 3
print(faculty.statisticalSubjectByType())
print("=============================================")
# 4
print(faculty.findSubject("Nguyễn Thị Phương Trâm", "Tiên quyết"))
print("=============================================")



