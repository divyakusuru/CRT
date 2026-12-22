def fun(s,i,r):
    if(i==0):
        r.append(s)
        return
    
    t1=s+s.replace(s[i],s[i].lower())
    t2=s+s.replace(s[i],s[i].upper())
    fun(t1,i+1,r)
    fun(t2,i+1,r)
    return
s="aBc"
t=""
r=[]
fun(s,0,r)
print(r)
