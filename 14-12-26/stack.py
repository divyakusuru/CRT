global top
def push(n):
    if(top==len(l)-1):
        print("Stack Overflow")
    else:
        top += 1
        l[top] = n

def pop():
    if(top==-1):
        print("Stack Underflow")
    else:
        top -= 1

def peek():
    if(top==-1):
        print("Stack is empty")
    else:
        return l[top]

def display():
    if(top==-1):
        print("Stack is empty")
    else:
        for i in range(top,-1,-1):
            print(l[i])

def seek():
    if(top==-1):
        print("Stack is empty")
    else:
        return l[top]

def remove(n):
    if(top==-1):
        print("Stack is empty")
    else:
        for i in range(top,-1,-1):
            if(l[i]==n):
                t=l[i]
        for i in range(n,top+1):
            if(i==top):
                l[i]=t
            else:
                l[i]=l[i+1]
        print(l[top])
        pop()


l=[0]*15
np=int(input())
for i in range(np):
    ip=input()
    if(ip[0] in '16'):
        x,y=map(int,input().split())
        if(x==1):
            push(y)
        elif(x==6):
            remove(y)
    else:
        x=int(ip[0])
        if(x==2):
            pop()
        elif(x==3):
            print(seek())
        elif(x==4):
            print(top)
        elif(x==5):
            print(display())
        else:
            print("Invalid Input")
        
