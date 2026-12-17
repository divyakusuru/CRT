l=[5,9,7,2,6,4,10,11]
p1=int(input())
p2=int(input())
t=l[p1]
for i in range(p1,p2+1):
        l[i]=l[i+1]
l[p1]=t
print(l)