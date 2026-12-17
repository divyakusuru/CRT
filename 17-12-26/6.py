l=[2,1,4,3,0,0,1,2,3,5]
k=4
sum=0
mn=9999999
 
for i in range(0,k+1):
    sum+=l[i]
    mn=min(mn,sum)
for i in range(k,len(l)):
    sum+=l[i]-l[i-k]
    mn=min(mn,sum)
print(mn)