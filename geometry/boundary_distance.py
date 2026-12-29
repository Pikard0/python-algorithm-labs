a,b,c=map(int,input().split())
x1,y1,x2,y2,z2=map(int,input().split())
if x2==0:
    x2=x2-z2
elif x2==a:
    x2=x2+z2
elif y2==0:
    y2=y2-z2
elif y2 == b:
    y2=y2+z2
print((((x2-x1)**2+(y2-y1)**2))**0.5)