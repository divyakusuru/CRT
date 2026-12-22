def even(l,i):
    if(i>=len(l)):
        return
    if(l[i]%2==0):
        l.remove(l[i])
        even(l,i)
    else:
        even(l,i+1)
l=[1,4,6,3,5,2,8,7,9]
even(l,0)
print(l)
