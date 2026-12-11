li = ['blank','black','blink','blem']
words = set(li)
short_len = min(words,key=len)

prefix = ""

for i in range(len(short_len)):
    char = short_len[i]
    c = 0
    if all(word[i]==char for word in words):
        prefix += char
    else:
        break
print(prefix)
