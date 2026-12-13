p=4
q=6
for k in range(1,6):
    for i in range(1,10):
         if(i<=p):
              print(" ",end=" ")
         elif(i>p and i<q):
              print("*",end=" ")
         else:
              print(" ",end=" ") 
    p-=1
    q+=1
       
    print()