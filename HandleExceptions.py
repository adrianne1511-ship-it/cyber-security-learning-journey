sales_values = []

# Enter sales values
while True:
    try:
        user_input = input("Enter a sales value (or 'done' to finish): ")

        if user_input.lower() == "done":
            break

        sales = float(user_input)
        sales_values.append(sales)

    except ValueError:
        print("Invalid input. Please enter a number or 'done'.")

# Calculate total sales
try:
    print("Sales values:", sales_values)

    number = int(input("How many sales figures would you like to add? "))

    if number < 0 or number > len(sales_values):
        raise ValueError("Please enter a valid number of sales figures.")

    total = sum(sales_values[:number])

    print("Total sales:", total)

except ValueError as e:
    print("Error:", e)

