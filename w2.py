n = int(input("Enter a number: "))
i = 1
sum = 0
while i <= n:
    sum = sum + i
    i = i + 1
print("Sum of natural numbers:", sum)

s=int(input("enter value:"))
r=0
while s>0:
    d=s%10
    r=r*10+d
    s=s//10
print("reversed number:",r)
