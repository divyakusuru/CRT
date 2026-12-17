l=[6,7,8,11,12,13,5]
t=l[len(l)-1]
for i in range(len(l)-1,-1,-1):
    if(i==0):
        l[i]=t
    else:
        l[i]=l[i-1]
print(l)