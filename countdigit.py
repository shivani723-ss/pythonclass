n=int(input("enter digit:"))
count=0
while n>0:
    n=n//10
    count+=1
    print('no.of digits:',count)
