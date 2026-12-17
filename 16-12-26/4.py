 
def PSE(l):
    t=[]
    r=[]
    i=0
    while(i<len(l)):
        while(len(t)!=0 and l[t[-1]]>l[i]):
          t.pop()
        if(len(t)==0):
            r.append(0)
            t.append(i)
        elif(l[t[-1]]<=l[i]):
            r.append(t[-1])
            t.append(i)
     
        i+=1
    return r


def NSE(l):
     
    t=[]
    r=[]
    i=len(l)-1
    while(i>=0):
        while(len(t)!=0 and l[t[-1]]>l[i]):
          t.pop()
        if(len(t)==0):
             r.append(0)
             t.append(i)
        elif(l[t[-1]]<=l[i]):
            r.append(t[-1])
            t.append(i)
     
        i-=1
    return r[::-1]
l=[6,2,5,6,1,5,4]
maxarea=0
for i in range(len(l)):
 
    pse=[]
    nse=[]
    pse=PSE(l)
    nse=NSE(l)
    #w=((i-pse[i]-1)+(nse[i]-i))
    area=l[i]*((i-pse[i]-1)+(nse[i]-i))
    maxarea=max(maxarea,area)
print(maxarea)


