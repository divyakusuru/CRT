
def fun(l,t,k,r):
    
    if(len(l)==0):
        if(sum(t)==k):
            r.append(t)
            return 1
        return 0
    t1=t.copy()
    t2=t.copy()
    t1.append(l[0])
    l1=l[1:]
    c1=fun(l1,t1,k,r)
    c2=fun(l1,t2,k,r)
    return c1+c2
l=[1,1,2,1]
t=[]
r=[]
 
k=2
c=fun(l,t,k,r)
print(c)
 
 

 