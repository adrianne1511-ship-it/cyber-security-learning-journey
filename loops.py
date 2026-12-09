total1 = 0
total2 = 0

# First loop: runs five times
for i in range(5):
    value = float(input("Enter a value: "))
    total1 += value

# Second loop: continues until a negative value is entered
while True:
    value = float(input("Enter a value (negative to stop): "))

    if value < 0:
        break

    total2 += value

# Display both totals
print("First total:", total1)
print("Second total:", total2)