class Distance():
    def __init__(self,km=0,m=0,cm=0):
        self.km = km 
        self.m = m
        self.cm = cm 

    def getkm(self):
        return self.km 
    def setkm(self,newkm):
        self.km = newkm

    def getm(self):
        return self.m 
    def setm(self,newm):
        self.m = newm

    def getcm(self):
        return self.cm 
    def setcm(self,newcm):
        self.cm = newcm

    def __add__(self, other):
        tcm = self.cm + other.cm
        em = tcm // 100
        tcm %= 100
        tm = self.m + other.m + em 
        ekm = tm // 1000
        tm %= 1000
        tkm = self.km + other.km + ekm
        return Distance(tkm,tm,tcm)

    def __sub__(self, other):
        # tcm = self.cm - other.cm
        # em = tcm // 100
        # tcm %= 100
        # tm = self.m - other.m + em 
        # ekm = tm // 1000
        # tm %= 1000
        # tkm = self.km - other.km + ekm
        # return Distance(tkm,tm,tcm)
        total1 = (self.km * 100000) + (self.m * 100) + self.cm
        total2 = (other.km * 100000) + (other.m * 100) + other.cm
        diff = total1 - total2
        sign = -1 if diff < 0 else 1
        diff = abs(diff)
        tkm = (diff//100000) * sign
        rem = diff % 100000
        tm = (rem//100) * sign 
        tcm = (rem%100) * sign 
        return Distance(tkm,tm,tcm)


    def __str__(self):
        return f'km:{self.km}   m:{self.m}  cm:{self.cm}'

d1 = Distance(2,750,80)
d2 = Distance(3,500,450)

addition = d1+d2
subtraction = d1-d2
print(d1)
print(d2)
print(addition)
print(subtraction)