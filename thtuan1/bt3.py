#3
def findM(n):
  total=0
  for i in range(n):
    total += i
    if(total>=n):
      return i-1
print(findM(20))