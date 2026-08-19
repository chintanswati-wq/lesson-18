try:
    num1, num2 = eval(input("Enter two numbers, seperated by a coma:"))
    result = num1 / num2

except ZeroDivisionError:
    print("division by zero is error!!")

except SyntaxError:
    print("Coma is missing. Enter numbers seperated by coma like this 1, 2")

except:
    print("Wrong input")

else:
    print("No exceptions")

finally:
    print("This will execute no matter what")