def task1():
    n=int(input("Enter a number: "))
    L =[]
    for i in range(-4,n+1):
        L.append(i)
    return L
print(task1())
print("Min value in L: "+str(min(task1())))
print("Max value in L"+str(max(task1())))
print("Sum of all emlements in L: " +str(sum(task1())))
print(sorted(task1()))
negativeNumbers = [x for x in task1() if x < 0]
positiveNumbers = [x for x in task1() if x > 0]
print(negativeNumbers)
print(positiveNumbers)