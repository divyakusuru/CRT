l=[5,14,9,4,2,3,6,4]
for k in range(len(l)):
    f=0
    for i in range(len(l)-1-k):
        if(l[i]>l[i+1]):
            f=1
            l[i],l[i+1]=l[i+1],l[i]
    if(f==0):
        break   
print(l) 
        