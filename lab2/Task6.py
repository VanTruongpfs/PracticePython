# 6.1
def distinctWords(words, ):
    listOfWords = words.split()
    distinct = []
    for word in listOfWords:
        if word not in distinct:
            distinct.append(word)
    return distinct

words = """What have I
        What have I
        What have I done to deserve this"""
print(distinctWords(words))
# 6.2
def indicesOfWords(words):
    lst = words.split()
    dictionary = {}
    lines = [line.strip() for line in words.split('\n')]
    index = 0
    end_positions = []
    for line in lines:
        index += len(line.split())
        end_positions.append(index)
    for word in distinctWords(words):
        for i in range(len(lst)):
            if word == lst[i]:
                if word in dictionary:
                   if(i+1 not in end_positions):
                       dictionary[word].append(i + 1)
                   else:
                       dictionary[word].append(-(i + 1))
                else:
                    if (i + 1 not in end_positions):
                        dictionary.setdefault(word,[]).append(i+1)
                    else:
                        dictionary.setdefault(word,[]).append(-(i+1))
    return dictionary

print(indicesOfWords(words))
# 6.3
def mostApperentWord(words):
    list={}
    max=-1
    dictionary=indicesOfWords(words)
    for value in dictionary.values():
        if max < len(value):
            max=len(value)

    for value in dictionary:
        if max == len(dictionary[value]):
            list.update({value:len(dictionary[value])})
    return list
print(mostApperentWord(words))
# 6.4
def display(dictionary):
    maxIndex=max(abs(i) for v in dictionary.values() for i in v)
    result = [[] for _ in range(maxIndex + 1)]
    for key, value in dictionary.items():
        for index in value:
            if index<0:
                result[-index].append(key+'\n')
            else:
                result[index].append(key+' ')
    str = ''.join(''.join(words) for words in result).strip()
    return str
print(display(indicesOfWords(words)))
