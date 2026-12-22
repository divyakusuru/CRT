s="abaccdeeefeeda"
k=3
d={}
i=0
j=0
mx=0
while(j<len(s)):
    d[s[j]]=d.get(s[j],0)+1
    if(len(d)==3):
        mx=max(mx,j-i+1)
    if(len(d)>3):
        d[s[i]]-=1
           
        if(d[s[i]]==0):
            del d[s[i]]
        i+=1
        
    j+=1
print(mx)