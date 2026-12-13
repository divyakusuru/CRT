def prime(n):
    f=0
    for i in range(2,int(n**0.5)):
        if(n%i==0):
            f=1
            break
    if(f==0):
        return True
    else:
        return False

import math
n=int(input())
c=int(math.log10(n))+1
n1=n
f=0
if(prime(n)):
    while(n1==n):
        d=n%10
        n=n//10
        n=(d*(10**(c-1)))+n
        if(prime(n)):
            f+=1
        else:
            break
    if(f==(c-1)):
      print("circular prime")
else:
    print("Not a circular prime")
          
    

 




