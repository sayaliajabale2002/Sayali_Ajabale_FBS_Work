d = {}
n = int(input('enter length of dictionary: '))
for i in range(n):
    key = input(f'enter key for index {i}: ')
    value = input(f'enter value for index {i}: ')
    d[key] = value

print(d)