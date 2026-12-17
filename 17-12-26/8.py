l=[3,-1,-2,12,-3,0,4,1]
k=3
i=0
j=0
t=[]
ans=[]
while(j<len(l)):
    if(l[j]<0):
        t.append(l[j])
    if(j-i+1==k):
        if(len(t)==0):
            ans.append(0)
        else:
            ans.append(t[0])
            if(l[i]==t[0]):
                t.pop(0)
   
        i+=1
    j+=1
    
print(ans)
