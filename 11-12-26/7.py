def isprime(n):
    f=0
    for i in range(2,int((n**0.5)+1)):
        if(n%i==0):
            f=1
    if(f==0):
        return True
    else:
        return False
l=[52,79,2,5,14,15,19,21,23]
i=0
j=len(l)-1
while i<j:
    if (isprime(l[i])):
        i+=1
    if(not isprime(l[j])):
        j-=1
    if(not isprime(l[i]) and isprime(l[j])):
        l[i],l[j]=l[j],l[i]
        i+=1
        j-=1
print(l)

