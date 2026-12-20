l=[1,1,1,2,0,1,4,1,1,1,1,2]
i=0
j=0
sum=0
k=5
mx=0
while(j<len(l)):
    sum+=l[j]
    while(sum>k):
        sum-=l[i]
        i+=1
    if(sum<=k):    
        if(sum==k):
            mx=max(mx,j-i+1)
        j+=1

                        
print(mx)
