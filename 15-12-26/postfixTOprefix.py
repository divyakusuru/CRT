s=input()
t=[]
for i in range(len(s)):
    if(s[i].isalnum()):
        t.append(s[i])
    else:
        y=t.pop()
        x=t.pop()
        e=s[i]+x+y
        t.append(e)
print("".join(t))