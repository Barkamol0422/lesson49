n=int(input("Enter a number: "))
d=len(str(n))
result=0
temp=n
while temp>0:
    d=temp%10
    result+=d**3
    temp//=10

if n==result:
    print(n,"is armstrong number.")
else:
    print(n,"is not armstrong number.")
    
