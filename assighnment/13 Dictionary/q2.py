dict1 = {
    1 : 'a',
    2 : 'b',
    3 : 'c'
}

dict2 = {
    4 : 'd',
    5 : 'e'
}

for key,value in dict2.items():
    dict1[key] = value
print(dict1)