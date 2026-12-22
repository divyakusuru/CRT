def fun(l):
    if(len(l)==0):
        return 
    x=l.pop()
    fun(l)
    l.insert(0,x)
    return 
l=[4,5,1,2]
fun(l)
print(l)