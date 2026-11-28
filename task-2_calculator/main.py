
a=float(input("Enter your first number:"))
b=float(input("Enter your second number:"))
print("your first number:",a)
print("your second number:",b)
print("1. Addition")
print("2. substraction")
print("3. multiplication")
print("4. Devision")
choice=int(input("Enter your choice:"))
if choice==1:
    print(a+b)
elif choice==2:
  print(a-b)
elif choice==3:
   print(a*b)
elif choice==4:
    if b==0:
       print("cannot devisible by 0")
    else:
      print(a/b)
else:
   print("invalid choice")


