s="]{(){}("
t=[]
ub=0
for i in range(len(s)):
    if(len(t)==0 and s[i] in "}])"):
        ub+=1
    elif(s[i] in "({["):
        t.append(s[i])
    elif((s[i]==')' and t[-1]=='(') or (s[i]==']' and t[-1]=='[') or (s[i]=='}' and t[-1]=='{')):
        t.pop()
    else:
        ub+=1
print(len(t)+ub)
    
    
