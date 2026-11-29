def add(a, b):
    return a + b
def subtraction(a, b):
    return a-b
def multiplication(a, b):
    return a*b
def division(a, b):
    return a/b
while True:
 try:
    a=float(input("Enter your first number:"))
    b=float(input("Enter your second number:"))
 except ValueError:
   print("Please enter valid numbers.")
   continue
   
 print("your first number:",a)
 print("your second number:",b)
 print("1. addition")
 print("2. subtraction")
 print("3. multiplication")
 print("4. division")
 print("5. Perform all calculation")

 
 try:
  choice=int(input("Enter your choice:"))
 except ValueError:
  print("Please enter a valid menu number")
  exit()
 if choice==1:
    print(add(a, b))
 elif choice==2:
  print(subtraction(a, b))
 elif choice==3:
   print(multiplication(a, b))
 elif choice==4:
    if b==0:
       print("Cannot divisible by 0")
    else:
      print(division(a, b))
 elif choice==5:
   print('addition:',add(a,b))
   print('subtraction:',subtraction(a,b))
   print('multiplication:',multiplication(a, b))
   if b==0:
          print("Cannot divide by 0")
   else:
         print('division:',division(a, b))

 else:
   print("invalid choice")

 while True:
    again = input("Do you want the calculation again? (yes/no):").lower()

    if again in ("yes", "y"):
        break

    elif again in ("no", "n"):
        print("Thank you for using the calculator")
        exit()

    else:
        print("Please enter yes or no")