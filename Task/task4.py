user_input = int(input("Enter a number: "))

for number in range(2, user_input + 1):
    for i in range(2, number):
        if number % i == 0:
            break
    else:
        print(number)