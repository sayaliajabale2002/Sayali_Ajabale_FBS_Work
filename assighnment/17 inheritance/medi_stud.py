from student_class import Student

class MedicalStudent(Student):
    def __init__(self, id=999, name='abc', age=10, percentage=50, datamember ='xyz', internshipmark=20):
        super().__init__(id, name, age, percentage)
        self.datamember = datamember 
        self.internshipmark = internshipmark

    def display(self):
        super().display()
        print(f'Data Member = {self.datamember}\tMarks of Internship = {self.internshipmark}\tRank = {self.calculate_Rank()}')

    def accept(self):
        super().accept()
        self.datamember = input('enter Student Data member: ')
        self.internshipmark = int(input('enter Student Internship Marks out of 20: '))

    def calculate_Rank(self):
        total_score = (self.percentage * 0.8) + (self.internshipmark * 0.2)
        if total_score >= 90:
            return 'A+'
        elif total_score >=80:
            return 'A'
        elif total_score >=70:
            return 'B+'
        elif total_score >=60:
            return 'B'
        elif total_score >=50:
            return 'C+'
        elif total_score >=35:
            return 'C'
        else:
            return 'Fail'

    def __str__(self):
        return (f'{super().__str__()}\tData Member = {self.datamember}\t Internship Marks = {self.internshipmark}\t Rank = {self.calculate_Rank()}')

# m1 = MedicalStudent()
# m1.accept()
# m1.display()
# print(m1)