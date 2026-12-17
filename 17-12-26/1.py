t=[]
s="reallazy"
for i in range(len(s)):
    if(len(t)>0 and s[i]==t[-1]):
        t.pop()
    else:
        t.append(s[i])
print("".join(t))
 
