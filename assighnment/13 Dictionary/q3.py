d = {1: 'a', 2: 'b', 3: 'c', 4: 'd', 5: 'e','apple':2}

search = input('enter key: ')

for key in d:
    if(search == str(key)):
        print(f'{search} key exists')
        break
else:
    print(f'{search} key not exists')
