p=5
n=4
for k in range(1,8):
    for i in range(1,6):
        if(i<p):
            print("*",end=" ")
        else:
            print("@",end=" ")
    if(k<n):
        p-=1
    else:
        p+=1
    print()