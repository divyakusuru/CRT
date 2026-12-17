l=[2,1,4,3,4,6,1,2,3,5]
k=4
p=1
ans=[]
for i in range(0,k+1):
    p*=l[i]
ans.append(p)
for i in range(k,len(l)):
    p*=l[i]/l[i-k]
    ans.append(p)
print(ans)
