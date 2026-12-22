def fun(l,i,k):
    if(i<0):
        return 
    if(i==k):
        l.remove(l[i])
    fun(l,i-1,k)
    return 
l=[4,5,1,2,8,5,6]
k=3
fun(l,len(l)-1,k)
print(l)