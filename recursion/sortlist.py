def mini(l,i,mn):
    if i==len(l):
        return mn
    if(l[i]<mn):
        mn=l[i]
    return mini(l,i+1,mn)
def sortlist(l,res):
    if len(l)==0:
        return res
    mn=mini(l,0,l[0])
    res.append(mn)
    l.remove(mn)
    return sortlist(l,res)
   
l=[4,5,2,3,1,7,8] 
r=sortlist(l,[])   
print(r)
    