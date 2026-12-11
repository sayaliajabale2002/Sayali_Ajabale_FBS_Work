li = [1,2,3,4,5,2,1,4,5,3,1,2,6]
unique = set(li)
print(unique)

# d = {}
# for i in li:
#     if i not in d:
#         d[i] = 1
#     else:
#         d[i] += 1
# print(d)

for i in unique:
    f = li.count(i)
    print(f'total frequency of {i} = {f}')