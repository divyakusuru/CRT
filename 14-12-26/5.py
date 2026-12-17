s=input()
r=""
t=[]
d={'^':3,'*':2,'/':2,'+':1,'-':1}
for i in range(len(s)):
    if(s[i].isalnum()):
        r+=s[i]
    elif(s[i]==')'):
        while(len(t)>0 and t[-1]!='('):
            r+=t.pop(-1)
        t.pop()
    elif(s[i]=='('):
        t.append(s[i])
    elif(s[i] in '+-*/^'): 
        while(len(t)>0 and t[-1]!='(' and d[t[-1]]>=d[s[i]]):
            r+=t.pop(-1)
        t.append(s[i])
     
while(len(t)>0):
    r+=t.pop(-1)
print(r)

        