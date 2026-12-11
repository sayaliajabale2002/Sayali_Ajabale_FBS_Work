class Shirt():
    charge = 10
    @staticmethod
    def setCharge(charge):
        Shirt.charge = charge

    def __init__(self,sid=101,sname='abc',type='formal',price=500,size='Medium'):
        self.id = sid
        self.name = sname
        self.type = type 
        self.price = price 
        self.size = size 

    def priceChange(self):
        small = self.price
        medium = ((small/100)*(Shirt.charge)) + small
        large = ((medium/100)*(Shirt.charge)) + medium 
        xlarge = ((large/100)*(Shirt.charge)) + large

        if(self.size == 'small'):
            self.price = small
            print(self.price)
        elif(self.size == 'medium'):
            self.price = medium
            print(self.price)
        elif(self.size == 'large'):
            self.price = large 
            print(self.price)
        elif(self.size == 'xlarge'):
            self.price = xlarge
            print(self.price)
        else:
            self.price = small 
            print(self.price)

    def showShirt(self):
        print(f'sid = {self.id}, sname = {self.name}, type = {self.type}, price = {self.price}, size = {self.size}')
    # def __del__(self):
    #     print('object deleted')

s1 = Shirt()
s1.showShirt()
s2 = Shirt(202,'black','normal',1000,'xlarge')
s2.showShirt()
s2.priceChange()