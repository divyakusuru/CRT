p=5
q=5
n=5
for k in range(1,10):
    for i in range(1,10):
         if(i<=p):
              print("*",end=" ")
         elif(i>p and i<q):
              print("@",end=" ")
         else:
              print("*",end=" ") 
    if(k<n):
         p-=1
         q+=1
    else:
         p+=1
         q-=1
    print()