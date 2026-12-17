s=input()
t=[]
for i in range(len(s)):
    if(s[i].isalnum()):
        t.append(s[i])
    else:
        y=t.pop()
        x=t.pop()
        e='('+x+s[i]+y+')'
        t.append(e)
print("".join(t))