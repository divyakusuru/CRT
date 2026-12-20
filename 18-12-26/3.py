l=[5,2,2,1,5,2,3,5,5]
i=0
j=0
sum=0
cnt=0
k=10
while(j<len(l)):
    sum+=l[j]
    while(j<=len(l) and sum>k):
        sum-=l[i]
        i+=1
    if(sum<=k):
            j+=1
            if(sum==k):
                 print(l[i:j])
                 cnt+=1      
print(cnt)
