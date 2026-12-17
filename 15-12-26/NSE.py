l=[5,6,14,19,16,24,1,2,19]
t=[]
r=[]
i=len(l)-1
while(i>=0):
    while(len(t)!=0 and t[-1]>l[i]):
          t.pop()
    if(len(t)==0):
        r.append(-1)
        t.append(l[i])
    elif(t[-1]<=l[i]):
         r.append(t[-1])
         t.append(l[i])
     
    i-=1
print(r[::-1])