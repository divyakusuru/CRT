s1=input()
s2=input()
d={}
for i in s1:
    d[i]=d.get(i,0)+1
for i in s2:
    d[i]=d.get(i,2)-1
f=0
for i in d.values():
    if(i!=0):
        f=1
        break
if(f==0):
    print("anagram")
else:
    print("not anagram")