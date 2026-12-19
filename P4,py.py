num1=float(input("enter first number:"))
num2=float(input("enter second number:"))

print("addition=",num1+num2)
print("multiplication=",num1*num2)
if num2!=0:
    print("division=",num1/num2)
    print("floor division=",num1//num2)
    print("modulus=",num1%num2)
else:
    print("Division,Floor Division and Modulus are not defined for zero divider")
print("exponential=",num1**num2)
