p=0
q=8
for k in range(0,5):
    for i in range(0,9):
         if(i<=p):
              print(" ",end=" ")
         elif(i>p and i<q):
              print("*",end=" ")
         else:
              print(" ",end=" ") 
    p+=1
    q-=1
       
    print()