class Book():
    count = 0
    def __init__(self,bid=1,bname='abc',price=200,author='xyz'):
        self.id = bid
        self.name = bname 
        self.price = price
        self.author = author 
        Book.count += 1

    def showBook(self):
        print(f'bid={self.id}, bname={self.name}, price={self.price}, author={self.author}, total books = {Book.count}')
    # def __del__(self):
    #     print('object is deleted')

b1 = Book()
b1.showBook()
b2 = Book(101,'cat',499,'maya')
b2.showBook()
b3 = Book()
b3.showBook()