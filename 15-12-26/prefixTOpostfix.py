s1=input()
s=s1[::-1]
t=[]
for i in range(len(s)):
    if(s[i].isalnum()):
        t.append(s[i])
    else:
        x=t.pop()
        y=t.pop()
        e=x+y+s[i]
        t.append(e)
print("".join(t))