d = {'a': 2, 'b': 3, 'c': 4, 'd': 5}

mul = 1
for key,value in d.items():
    mul *= value
print(mul)