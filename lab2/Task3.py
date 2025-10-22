def isSorted(list):
    return list == sorted(list) or list == sorted(list,reverse=True)
list = [1, 1, 1, 1]
print(isSorted(list))