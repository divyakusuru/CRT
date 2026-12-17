l=[3,5,1,2,0,0,1,3,4,0]
i=0
j=i+2
ans=[]
while(i<=len(l)-2 and j<len(l)):
    sum=0
    for k in range(i,j+1):
        sum+=l[k]
    ans.append(sum)
    i+=1
    j+=1
print(ans)
