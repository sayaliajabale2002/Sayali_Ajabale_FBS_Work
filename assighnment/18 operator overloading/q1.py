class ComplexNum:
    def __init__(self,real=0,imag=0):
        self.rnum = real
        self.inum = imag

    def get_inum(self):
        return self.inum
    def set_inum(self,new_inum):
        self.inum = new_inum

    def get_rnum(self):
        return self.rnum
    def set_inum(self,new_rnum):
        self.rnum = new_rnum

    def display(self):
        print(f'data members: real = {self.rnum} + imaginary = {self.inum}')

    def __add__(self, other):
        t_rnum = self.rnum + other.rnum
        t_inum = self.inum + other.inum
        return ComplexNum(t_rnum,t_inum)
    
    def __sub__(self, other):
            t_rnum = self.rnum - other.rnum
            t_inum = self.inum - other.inum
            return ComplexNum(t_rnum,t_inum)

    def __str__(self):
        if self.inum >= 0:
            sign = "+"
        else:
            sign = "-"
        return f'{self.rnum} {sign} {abs(self.inum)}i'

c1 = ComplexNum(4,5)
c2 = ComplexNum(2,-7)
addition = c1 + c2
subtraction = c1 - c2
print(c1)
print(c2)
print(addition)
print(subtraction)