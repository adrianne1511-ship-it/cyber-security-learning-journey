
message = [
    "Coding is fun",
    "Python is not code, but a way of life",
    "We learn Python the fun way",
    "We code, because we can"
]

while True:
    print("-----------------------------")
    print("Menu system")
    print("-----------------------------")
    print("1. Guess the number")
    print("2. Calculate time")
    print("3. Print something")
    print("4. Change a print option")
    print("5. Exit")
    print("-----------------------------")

    option = int(input("What option would you like? "))

    if option == 1:
        guess = int(input("Guess the number: "))

        if guess == 543:
            print("You guessed the number! It is 543")
        elif guess < 543:
            print("The number you entered is too low")
        else:
            print("The number you entered is too high")

    elif option == 2:
        time = input("Enter the time (e.g. 13:00): ")
        hour = int(time.split(":")[0])

        if 8 <= hour <= 17:
            print("Inside working hours")
        else:
            print("Private time")

    elif option == 3:
        index = int(input("Enter a number between 0 and 3: "))

        if 0 <= index <= 3:
            print(message[index])
        else:
            print("Invalid number")

    elif option == 4:
        index = int(input("Which message do you want to change (0-3)? "))

        if 0 <= index <= 3:
            new_message = input("Enter the new message: ")
            message[index] = new_message
            print(message)
        else:
            print("Invalid number")

    elif option == 5:
        print("Exiting the program.")
        break

    else:
        print("Invalid option. Please try again.")

