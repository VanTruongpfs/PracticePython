#1
def isTriangle(a,b,c):
  if(a+b>c and a+c>b and b+c>a):
    return True
  else:
    return False
def triangleType(a,b,c):
  if(isTriangle(a,b,c)):
    if(a==b==c):
      return 'Equilateral Triangle'
    elif(a==b or a==c or b==c):
      return 'Isosceles Triangle'
    else:
      return 'Scalene Triangle'
  else:
    return 'not Triangle'
print(triangleType(3, 4, 5))