# task 1

weight = float(input("Enter your weight: "))
height = float(input("Enter your height: "))

BMI = weight / (height ** 2)

if BMI < 19:
    print("underweight")

elif BMI <= 25:
    print("normalweight")

else:
    print("overweight")


# task 2

number1 = float(input("Enter number1: "))
number2 = float(input("Enter number2: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print(number1 + number2)

elif operator == "-":
    print(number1 - number2)

elif operator == "*":
    print(number1 * number2)

elif operator == "/":
    if number2 == 0:
        print("Cannot divide by zero")
    else:
        print(number1 / number2)

else:
    print("Invalid operator")


# task 3

number1 = float(input("Enter number1: "))
number2 = float(input("Enter number2: "))
number3 = float(input("Enter number3: "))

if number1 == number2 or number1 == number3 or number2 == number3:
    print("Enter different numbers")

else:
    if number1 > number2 and number1 > number3:
        print(number1)

    elif number2 > number1 and number2 > number3:
        print(number2)

    else:
        print(number3)
