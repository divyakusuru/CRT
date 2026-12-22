def duplicates(l,i):
    if(i>=len(l)):
        return
    if(l[i] in l[:i]):
        l.remove(l[i])
        duplicates(l,i)
    else:
        duplicates(l,i+1)
l=[1,4,6,3,5,1,4,3,5,5,6]
duplicates(l,0)
print(l)
