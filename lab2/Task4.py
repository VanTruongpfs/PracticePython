def fillNegative(list):
    for i in range(0, len(list)):
        if list[i] ==-1 and list[i-1] != -1 and list[i+1] != -1:
            list[i] = list[i-1] if list[i-1]<=list[i+1] else list[i+1]
    return list
list = [10, 11, 12, -1, 14, 16, 17, 19, 20]
print(fillNegative(list))