l=[5,6,6,7,7,6,7,5]
d={}
i=0
j=0
mx=0
while(j<len(l)):
    d[l[j]]=d.get(l[j],0)+1
    if(len(d)==2):
        mx=max(mx,j-i+1)
    if(len(d)>2):
        d[l[i]]-=1
       
        if(d[l[i]]==0):
            del d[l[i]]
        i+=1
    
    j+=1
print(mx)
