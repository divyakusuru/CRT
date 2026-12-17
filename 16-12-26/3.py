s="[A[BC][DE]]"
t=[]
pos=2
for i in range(pos,len(s)):
    if(s[i]=='['):
        t.append(s[i])
    elif(s[i]==']' and t[-1]=='['):
        t.pop()
        if(len(t)==0):
            print(i)
            break
