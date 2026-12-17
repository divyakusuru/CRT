l=list(map(int,input().split(',')))
res=[]

for i in range(len(l)):
    f=0
    for j in range(i+1,len(l)):
        if(l[i]>l[j]):
            f=1
            res.append(l[j])
            break
    if(f==0):
        res.append(-1)
print(res)
            