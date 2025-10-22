#6.1
def sum(n):
  if(n==1):
    return 1
  if(n>0):
    return (-1)**(n+1)*n + sum(n-1)
print('6.1' , end=' ')
print(sum(4))

#6.2
def factorial(n):
  if(n==1):
    return 1
  return n*factorial(n-1)

def sumFactorial(n):
  if n==1:
    return 1
  if(n>0):
    return factorial(n) + sumFactorial(n - 1)
print('6.2' , end=' ')
print(sumFactorial(3))

#6.3
def sumPower(n):
  if(n==1):
    return 1
  else:
    return n**2 + sumPower(n-1)
print('6.3', end=' ')
print(sumPower(5))

#6.4
def algebra4(n):
    s=0
    x=1
    i=0
    while(i<=2*n):
        s+=1/x
        i+=2
        x*=i
    return s
print('6.4', end=' ')
print(algebra4(2))
