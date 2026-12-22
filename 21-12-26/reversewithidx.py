def fun(l,i):
    if(i<0):
        return 
    x=l[i]
    fun(l,i-1)
    l[len(l)-1-i]=x
    return 
l=[4,5,1,2]
fun(l,len(l)-1)
print(l)