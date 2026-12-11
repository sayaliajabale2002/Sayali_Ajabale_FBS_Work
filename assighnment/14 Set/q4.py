value = 5
li = [1,2,3,4,5,6,2]
c = 0
# for i in range(len(li)-1):
#     for j in range(i+1,len(li)):
#         if(li[i]+li[j] == value):
#             print(li[i],li[j])
#             c += 1
# print(c)

num_set = set()
for num in li:
    diff = value - num 
    if diff in num_set:
        c += 1
        print(diff,num)
    num_set.add(num)
    print(num_set)