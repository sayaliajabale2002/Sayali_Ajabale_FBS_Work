text = "apple banana apple cherry banana apple cherry"

words = text.split()
# print(words)
# print(type(words))

d = {}

for i in words:
    if(i in d):
        d[i] += 1
    else:
        d[i] = 1

print(d)
for key, value in d.items():
    print(key, ":", value)


def singleNumber(nums: list[int]) -> int:
    d = {}
    for i in nums:
        if(i in d):
            d[i] += 1
        else:
            d[i] = 1
            
    for key,value in d.items():
        if(value == 1):
            return key

res = singleNumber([4,1,2,1,2])
print(res)