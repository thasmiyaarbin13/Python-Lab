while True:
    print("\n---MENU---")
    print("1.Check  Even or Odd")
    print("2.Longest of three numbers")
    print("3.Multiplication table")
    print("4.Prime number in range")
    print("5.EXIT")
    
    choice=input("enter your choice:")
    if choice=="1":
        n=int(input("enter a number:"))
        print(n,"is even" if n%2==0 else "is odd")
    elif choice=="2":
        a=float(input("enter first number:"))
        b=float(input("enter second number:"))
        c=float(input("enter third number:"))
        print("Longest number=",max(a,b,c))
    elif choice=="3":
        n=int(input("enter a number:"))
        print("multiplication table of",n)
        for i in range(1,11):
            print(n,"x",i,"=",n*i)
            
    elif choice=="4":
        start=int(input("enter start of range:"))
        end=int(input("enter end of range:"))
        print("prime number:",end=" ")
        
        for n in range(max(2,start),end+1):
            is_prime=True
            
            for i in range(2,int(n**0.5)+1):
                if n%i==0:
                    is_prime=False
                    break
            if is_prime:
                print(n,end=" ") 
        print()
    
    elif choice=="5":
        print("exiting program...")
                
    else:
        ("invalid choice.Try again.")