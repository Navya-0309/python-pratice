
a = int(input("Enter a value: "))
b = int(input("Enter b value: "))
c = int(input("Enter c value: "))

result1 = a + b + c
result2 = a - b - c
result3 = a * b * c

if a < 0 or b < 0 or c < 0:
    print("Negative values are not allowed")

else:
    choice = input("Choice (+, -, *): ")

    if choice == '+':
        print("Addition:", result1)

    elif choice == '-':
        print("Subtraction:", result2)

    elif choice == '*':
        print("Multiplication:", result3)

    else:
        print("Invalid choice")
