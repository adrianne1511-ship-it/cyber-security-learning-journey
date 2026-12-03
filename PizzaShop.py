
total = 0

# Pizza base
base = input("Choose pizza base (Thick/Thin): ").lower()

if base == "thick":
    print("Thick base: Kr 10")
    total += 10
elif base == "thin":
    print("Thin base: Kr 5")
    total += 5

# Pizza size
size = input("Choose pizza size (Small/Medium/Large): ").lower()

if size == "small":
    print("Small pizza: Kr 30")
    total += 30
elif size == "medium":
    print("Medium pizza: Kr 40")
    total += 40
elif size == "large":
    print("Large pizza: Kr 50")
    total += 50

# Basic sauce
sauce = input("Choose sauce (Tomato/Barbecue): ").lower()

if sauce == "tomato":
    print("Tomato sauce: Kr 5")
    total += 5
elif sauce == "barbecue":
    print("Barbecue sauce: Kr 10")
    total += 10

# Toppings
print("Choose toppings (yes/no):")

toppings = {
    "cheese": 5,
    "mushrooms": 3,
    "avocado": 7,
    "pineapple": 5,
    "bacon": 7,
    "chicken": 7,
    "fish": 6
}

for topping, price in toppings.items():
    choice = input(f"Add {topping.title()} (yes/no)? ").lower()

    if choice == "yes":
        print(f"{topping.title()}: Kr {price}")
        total += price

print("--------------------")
print(f"Total: Kr {total}")
