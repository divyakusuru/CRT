def rotate(l,p,q):
    t=l[q]
    for i in range(q,p,-1):
            l[i]=l[i-1]
    l[p]=t
    return l

l=[5,6,7,2,16,9,1,8]
for i in range(len(l)):
    j=i-1
    f=0
    while(j>=0):
        if(l[j]>l[i]):
            j-=1
        elif(l[j]<l[i]):
            f=1
            l=rotate(l,j+1,i)
            break
    if(f==0):
        l=rotate(l,j+1,i)
print(l)

            