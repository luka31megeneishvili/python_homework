a = int(input("Enter first leg: "))
b = int(input("Enter second leg: "))

c = (a ** 2 + b ** 2) ** 0.5
area = a * b / 2

print("Hypotenuse:", c)
print("Area:", area)

# Task 2

total_seconds = int(input("Enter seconds: "))

hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

print("Hours:", hours)
print("Minutes:", minutes)
print("Seconds:", seconds)