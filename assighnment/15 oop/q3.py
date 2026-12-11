class Shirt():
    def __init__(self,sid=101,sname='abc',type='formal',price=500,size='Medium'):
        self.id = sid
        self.name = sname
        self.type = type 
        self.price = price 
        self.size = size 
    def showShirt(self):
        print(f'sid = {self.id}, sname = {self.name}, type = {self.type}, price = {self.price}, size = {self.size}')
    # def __del__(self):
    #     print('object deleted')

s1 = Shirt()
s1.showShirt()
s2 = Shirt(202,'black','normal',2000,'small')
s2.showShirt()
        