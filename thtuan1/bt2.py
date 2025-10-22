#2
def isInside(x,y, w, h, x1, y1):
  if((x1<=x+w and y1<=y+h ) and (x1>=x and y1>=y)):
    return True
  else:
    return False
print(isInside(2,2,4,3,4,4))