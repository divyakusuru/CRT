t1=[]
t=[]
l=[2,9,6,7,1,4,3,7]
maxi=0
for i in range(len(l)):
    while(len(t1)!=0 and t[-1]>l[i]):
        maxi=max(maxi,t[-1]*(i-t1[-2]))
        t.pop()
        t1.pop()
    if(len(t)==0):
        t.append(len(l))
        
    elif(l[t1[-1]]<=l[i]):
        t.append(l[i])
    t1.append(i)
        
print(maxi)