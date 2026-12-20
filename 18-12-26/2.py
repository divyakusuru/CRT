l=[5,7,7,2,3,7,4,4,7,3]
i=0
j=0
s=[]
k=3
cnt=0
while(j<len(l)):
    s.append(l[j])
    if(j-i+1==k):
        if(len(set(s))==k):
            cnt+=1
        s.pop(0)
        i+=1
    j+=1
print(cnt)
        