li = [2,3,5,6,2,8]
s = set(li)
max = li[0]*li[1]
num1 = None
num2 = None

for i in s:
    for j in s:
        if(i!=j):
            product = i * j 
            if(product > max):
                max = product
                num1 = i
                num2 = j
print(f'max product is {max} of numbers {num1}, {num2}')