s=input()

l=[]
l=list(s)
j=len(l)-1
i=0
while(i<j):
    t=l[i]
    l[i]=l[j]
    l[j]=t
    i+=1
    j-=1
print("".join(l))