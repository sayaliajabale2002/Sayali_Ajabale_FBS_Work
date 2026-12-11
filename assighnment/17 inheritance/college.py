from student_class import Student
from engg_stud import EnggStudent
from medi_stud import MedicalStudent

class College:
    students = []
    def __init__(self,nstud = 50):
        self.nstud = nstud

    def AddStudent(self,stud):
        if(len(College.students) < self.nstud):
            College.students.append(stud)
            print(f'Student {stud.name} added successfully')
        else:
            print('College capacity full')

    def GetStudent(self,stud_id):
        for i in College.students:
            if i.id == stud_id:
                return i 
        return f'Student with ID {stud_id} not found'

    def RemoveStudent(self,stud_id):
        for i in College.students:
            if i.id == stud_id:
                College.students.remove(i)
                return (f'student with ID {stud_id} removed successfully')
        else:
            return (f'Student with ID {stud_id} not found')

    def __str__(self):
        if not College.students:
            return f'College capacity = {self.nstud} --> No student enrolled'
        result = f'college student list {len(College.students)}/{self.nstud}\n'
        for i in College.students:
            result += str(i) + '\n'
        return result.strip()
        
mycollege = College(5)
s1 = Student()
s1.accept()
e1 = EnggStudent()
# e1.accept()
m1 = MedicalStudent()
mycollege.AddStudent(s1)
mycollege.AddStudent(e1)
mycollege.AddStudent(m1)

# print(mycollege.GetStudent(101))
print(mycollege.RemoveStudent(101))


print(mycollege)