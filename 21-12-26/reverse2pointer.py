def fun(l,i,j):
    if(i>=j):
        return l
    l[i],l[j]=l[j],l[i]
    return fun(l,i+1,j-1)
l=[4,5,1,2]
fun(l,0,len(l)-1)
print(l)