#5
def taxiFare(d,t):
  total=0
  if(d>0):
    if(d<=1):
      total=10*d + t
      return total
    elif(d>1 and d<=10):
      total=(d-1)*5 + 10 + t
      return total
    else:
      total= (d-10)*2 + 9*5 + 10 + t
      return total
  else:
    return 0
print(taxiFare(20,1))