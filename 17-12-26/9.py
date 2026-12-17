s="abcdcbaaccba"
t="abac"
d={}
k=4
c=0
for i in t:
    d[i]=d.get(i,0)+1
i=0
j=0
while(j<len(s)):
    if(s[j] in d):
        d[s[j]]-=1
    if(j-i+1==k):
        l=sum(d.values())
        if(l==0):
            c+=1
        if(s[i] in d):
            d[s[i]]+=1
        i+=1
    
    j+=1
print(c)
    