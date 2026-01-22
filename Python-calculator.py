def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "b is not suppose to be zero"
    return a/b

print("Calculator")
print("1 - addition")
print("2 - substraction")
print("3 - multiplication")
print("4 - divition")
print("5 - Exit")

while True:
    choose=input("choose between(1-5): ")
    if choose == "5":
        print("Good Bye!")
        break

    try: 
        Num1=float(input("Enter the A value: "))
        Num2=float(input("Enter the B value: "))
    except ValueError:
        print("Enter the valid input!")
        continue

    if choose=="1":
        result=add(Num1,Num2)
    elif choose=="2":
        result=sub(Num1,Num2)
    elif choose=="3":
        result=mul(Num1,Num2)
    elif choose=="4":
        result=div(Num1,Num2)
    else:
        print("Invalid choice")
        continue

    if isinstance(result, float) and result.is_integer():
       result = int(result)
    #result=int(result)
    print("Result:", result)
    print()




