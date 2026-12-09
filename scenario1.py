n=int(input("Initial balance:"))
d=int(input("Call duration:"))
r=n-2*d
if n==0 or d==0:
    print("call stopped")
else:
    print("Amount have to pay:",r)
