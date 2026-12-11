li = [1,2,-1,0,-2,1]
target = 0
result = set()

for i in range(len(li)):
    for j in range(i+1,len(li)):
        for k in range(j+1,len(li)):
            if(li[i]+li[j]+li[k]==target):
                combination = tuple(sorted([li[i],li[j],li[k]]))
                result.add(combination)

print(result)
for item in result:
    print(item)
