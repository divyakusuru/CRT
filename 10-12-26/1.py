def nprime(t):
    c=0
    n=2
    while(True):
        f=0
        for i in range(2,int(n**0.5)+1):
            if(n%i==0):
                f=1
                break
        if(f==0):
            c+=1
            if(c==t):
                return n;
        n+=1
n=int(input())
sum=0
while(n>0):
    d=n%10
    sum+=nprime(d)
    n=n//10
print(sum)

