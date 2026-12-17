l=[1,2,1,3,4,3,3,4,2,1,2]
d={}
for i in l:
     d[i]=d.get(i,0)+1
t=[]
r=[]

i=len(l)-1
while(i>=0):
    while(len(t)!=0 and d[t[-1]]<=d[l[i]]):
          t.pop()
    if(len(t)==0):
        r.append(-1)
        t.append(l[i])
    elif(d[t[-1]]>d[l[i]]):
         r.append(t[-1])
         t.append(l[i])
     
    i-=1
print(r[::-1])