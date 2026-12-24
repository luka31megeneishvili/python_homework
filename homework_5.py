# Task 1

number = int(input("Enter a number: "))
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Factorial:", factorial)


# Task 2

for i in range(1, 10):
    for j in range(1, 10):
        print(i, "*", j, "=", i * j)


# Task 3

amount = 50

print("Amount to pay:", amount)

while amount > 0:
    money = int(input("Insert money: "))

    if money == 5 or money == 10 or money == 20:
        amount -= money

        if amount > 0:
            print("Remaining amount:", amount)
        else:
            print("Remaining amount:", 0)
    else:
        print("Insert a valid banknote")

print("Change:", -amount)