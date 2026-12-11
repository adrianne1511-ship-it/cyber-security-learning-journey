values = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

def value_generator():
    index = 0
    while True:
        yield values[index]
        index = (index + 1) % len(values)

# Create the generator
my_generator = value_generator()

# Call the generator
for i in range(15):
    print(next(my_generator))