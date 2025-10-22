def fill_missing_values(list, method):
    countNegativeOne = 0
    for x in list:
        if x==-1:
            countNegativeOne += 1
        if countNegativeOne > 1:
            return list
    if method == 'NN':
        for i in range(0, len(list)):
            if list[i] == -1 :
                list[i] = list[i - 1] if list[i - 1] <= list[i + 1] else list[i + 1]
    elif method == 'mean':
        for i in range(0, len(list)):
            if list[i] == -1 :
                value  = [x for x in list if x != -1]
                list[i] = sum(value) / len(value)
                break
    elif method == 'median':
        for i in range(0, len(list)):
            if list[i] == -1 and list[i - 1] != -1 and list[i + 1] != -1:
                if (len(list)-1) % 2 !=0:
                    midIndex = int(len(list)//2)
                    list[i] = list[midIndex]
                else:
                    midIndex = int(len(list)//2)
                    list[i] = list[midIndex]+list[midIndex+1]
    else:
        return list
    return list
lst = [9, 10, 11, 12, -1, 14, 16, 19, 20, 24]
# print(fill_missing_values(list, 'mean'))
# print(fill_missing_values(lst, 'NN'))
print(fill_missing_values(lst, 'median'))
