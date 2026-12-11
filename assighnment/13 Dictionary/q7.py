d = {1: 'a', 2: 'b', 3: 'c', 4: 'd', 5: 'e','apple':2}

r_key = input('enter key to remove: ')

for key in d:
    if(r_key == str(key)):
        d.pop(key)
        print(d)
        break
else:
    print('key is not present in dictionary')
