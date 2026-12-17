l=[6,7,8,11,12,13,5]
t=l[0]
for i in range(len(l)):
    if(i==len(l)-1):
        l[i]=t
    else:
        l[i]=l[i+1]
print(l)