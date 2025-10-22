#7
def drawTriangle(n):
    triangle=''
    for i in range(1, n+1):
        triangle+='X'*(2*i-1)+'\n'
    return triangle
def drawPyramid(n):
    pyramid=''
    for i in range(1,n+1):
        pyramid+=' '*(n-i)+'X'*(2*i-1)+'\n'
    return pyramid

print(drawTriangle(4))
print(drawPyramid(8))
