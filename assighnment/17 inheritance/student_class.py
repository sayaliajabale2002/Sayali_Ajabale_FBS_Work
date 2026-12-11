class Student():
    def __init__(self,id=999,name='abc',age=10,percentage=50):
        self.id = id
        self.name = name 
        self.age = age 
        self.percentage = percentage

    def display(self):
        print(f'id={self.id}\tname={self.name}\tage={self.age}\tpercentage={self.percentage}')

    def accept(self):
        self.id = int(input('enter Student ID: '))
        self.name = input('enter Student name: ')
        self.age = int(input('enter Student age: '))
        self.percentage = float(input('enter Student percentage: '))

    def calculate_Rank(self):
        if self.percentage >= 90:
            return 'A+'
        elif self.percentage >=80:
            return 'A'
        elif self.percentage >=70:
            return 'B+'
        elif self.percentage >=60:
            return 'B'
        elif self.percentage >=50:
            return 'C+'
        elif self.percentage >=35:
            return 'C'
        else:
            return 'Fail'

    # def __str__(self):
    #     return (f'ID = {self.id}\tName = {self.name}\tAge = {self.age}\tPercentage = {self.percentage}%\tRank = {self.calculate_Rank()}')
    def __str__(self):
            return (f'ID = {self.id}\tName = {self.name}\tAge = {self.age}\tPercentage = {self.percentage}%')

# s1 = Student()
# s1.accept()
# s1.display()
# print(s1)    