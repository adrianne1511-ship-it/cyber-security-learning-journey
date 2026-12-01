template = "My name is {}, I am {} years old and I live in {}."

name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")

result = template.format(name, age, city)

print(result)

invoice_number = 2
Item1 = 500.00
Item2 = 1200.00
total = Item1 + Item2

print(f"Invoice Number: {invoice_number:04d}")
print("_" * 49)
print("Item 1".ljust(30) + f"{Item1:>10.2f}")
print("Item 2".ljust(30) + f"{Item2:>10.2f}")
print("_" * 49)
print("Total".ljust(30) + f"{total:>10.2f}")
print("_" * 49)

