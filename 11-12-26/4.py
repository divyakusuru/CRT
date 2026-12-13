s=input()
l=[]
l=list(s)
i=0
j=len(s)-1
f=0
while(i<j):
    if(l[i]!=l[j]):
        f=1
        break
    else:
        i+=1
        j-=1
if(f==0):
    print("palindrome")
else:
    print("not palindrome")