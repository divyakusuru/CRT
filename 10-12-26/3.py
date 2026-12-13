 
s=input()
l=[]
 
for i in range(len(s)):
    if(s[i].isalpha()):
        l.append(s[i])
l.reverse()
res=[]
i=0
j=0
while i<len(s):
    if(s[i].isalpha()):
        res.append(l[j])
        i+=1
        j+=1
    else:
        n=""
        while(i<len(s) and s[i].isdigit()):
            n+=s[i]
            i+=1
        res.append(n[::-1])
print("".join(res))


             
        
 