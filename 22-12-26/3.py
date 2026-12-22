
def fun(l,t,r):
    
    if(len(l)==0):
        r.append(sum(t))
        return
    t1=t.copy()
    t2=t.copy()
    t1.append(l[0])
    l1=l[1:]
    fun(l1,t1,r)
    fun(l1,t2,r)
    return
l=[1,1,2,1]
t=[]
r=[]
fun(l,t,r)
print(r)

 