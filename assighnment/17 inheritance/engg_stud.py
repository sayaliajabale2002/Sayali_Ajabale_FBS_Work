from student_class import Student

class EnggStudent(Student):
    def __init__(self, id=999, name='abc', age=10, percentage=50, branch ='xyz', internalmarks=20):
        super().__init__(id, name, age, percentage)
        self.branch = branch 
        self.internalmarks = internalmarks

    def display(self):
        super().display()
        print(f'Branch = {self.branch}\tInternalMarks = {self.internalmarks}\tRank = {self.calculate_Rank()}')

    def accept(self):
        super().accept()
        self.branch = input('enter Student branch: ')
        self.internalmarks = int(input('enter Student Internal Marks out of 20: '))

    def calculate_Rank(self):
        total_score = (self.percentage * 0.8) + (self.internalmarks * 0.2)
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
        return (f'{super().__str__()}\tBranch = {self.branch}\t Internal Marks = {self.internalmarks}\t Rank = {self.calculate_Rank()}')

# e1 = EnggStudent()
# e1.accept()
# e1.display()
# print(e1)