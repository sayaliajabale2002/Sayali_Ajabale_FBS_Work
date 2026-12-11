class Product():
    discount_percent = 10 
    @staticmethod
    def setdiscount(discount):
        Product.discount_percent = discount

    def __init__(self,pid=123,pname='abc',price=10,quantity=5):
        self.id = pid
        self.name = pname
        self.price = price 
        self.quantity = quantity

    def applyDiscount(self):
        newprice = self.price - ((self.price/100)*(Product.discount_percent))
        print(f'price after applying discount = {newprice}')
    
    def showProduct(self):
        print(f'pid = {self.id}, pname = {self.name}, price = {self.price}, quantity = {self.quantity}')
    # def __del__(self):
    #     print('object is deleted')

p1 = Product()
p1.showProduct()
p1.applyDiscount()
p2 = Product(202,'pen',20,10)
p2.showProduct()
p2.applyDiscount()