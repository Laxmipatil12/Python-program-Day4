#print number from 1 to 10
for i in range(1,11):
    print(i)

#print number from 1 to 100
for i in range(2,101,2):
    print(i)

#print odd numbes from 1 to 100
for i in range(1,101,2):
    print(i)

#The sum of first N natural numbers
n=int(input("Enter N:"))
s=0
for i in range(1,n+1):
    s=s+i
    print("sum=",s)

#To find factorial of a number
n=int(input("Enter a number:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
    print("Factorial=",fact)
