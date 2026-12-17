l=[2,1,4,3,0,0,1,2,3,5]
k=4
sum=0
ans=[]
for i in range(0,k+1):
    sum+=l[i]
ans.append(sum)
for i in range(k,len(l)):
    sum+=l[i]-l[i-k]
    ans.append(sum)
print(ans)
