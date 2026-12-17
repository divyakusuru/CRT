l=[5,6,7,11,12,1,2,3]
res=[]
for i in range(len(l)):
    sum=0
    for j in range(i,len(l)):
        sum+=l[j]
    res.append(sum)
print(res)
