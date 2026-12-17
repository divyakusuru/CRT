l=[5,9,7,2,6,4,10,11]
p=int(input())
t=l[p]
for i in range(p,-1,-1):
    l[i]=l[i-1]
l[0]=t
print(l)