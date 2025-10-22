# 2.1
def countDistinctTokens(str):
    list=[]
    for token in str.split():
        if list.__contains__(token)==False:
            list.append(token)
    return len(list)

str = "Nong Lam University Ho Chi Minh City Viet Nam Nong Lam University"
print("Total distinct token: ",countDistinctTokens(str))
# 2.2
def countAppendTokens(str):
    dictionary={}
    for token in str.split(' '):
        if dictionary.__contains__(token)==False:
            dictionary.update({token:1})
        else:
            dictionary.update({token:dictionary.get(token)+1})
    return dictionary
print(countAppendTokens(str))
# 2.3
sortASC = sorted(countAppendTokens(str))
print(sortASC)
#2.4

def popularToken(str):
    dict = {}
    maxValue = max(countAppendTokens(str).values())
    d = countAppendTokens(str).keys()
    for token in d:
        if countAppendTokens(str).get(token) == maxValue:
            dict.update({token: countAppendTokens(str).get(token)})
    return dict
print(popularToken(str))
