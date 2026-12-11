words = {'bat','eat','tea','tan','ate','ant'}
anagram = {}
for word in words:
    w = ''.join(sorted(word))
    if w not in anagram:
        anagram[w] = []
    anagram[w].append(word)
print(anagram.values())
li = anagram.values()
print(list(li))