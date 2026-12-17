l=[6,7,8,11,12,13,5]
p=int(input())
t=l[p]
for i in range(p,len(l)-1):
    l[i]=l[i+1]
l[-1]=t
        
print(l)