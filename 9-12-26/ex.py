n=5
for i in range(n):
    for j in range(n):
        if(i==0 or i==n-1):
            print("*",end=" ")
        elif(i<=n//2):
            if(j>=i and j<n-i):
                print("*",end=" ")
            else:
                print(" ",end=" ")
        else:
            if(j>=n-i-1 and j<=i):
                print("*",end=" ")
            else:
                print(" ",end=" ")
    print()
          
     