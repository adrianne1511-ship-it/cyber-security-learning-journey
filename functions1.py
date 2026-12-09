age = 25  # Global variable

def ask_age():
    age = int(input("What is your age? "))  # Local variable
    print("Your age is:", age)

ask_age()

print("Global age:", age)


def my_function(a=1, b=2, c=3, d=4, e=5):
    print(a, b, c, d, e, sep=", ")

# Call the function using all default values
my_function()

# Call the function with some custom values
my_function(10, 20)

# Call the function by specifying which parameters to change
my_function(c=30, e=50)

# Call the function with a mix of positional and named parameters
my_function(100, d=400)



def increment_values(a, b, c):
    a += 1
    b += 1
    c += 1

    return a, b, c

# Call the function and assign the returned values
x, y, z = increment_values(10, 20, 30)

print(x)
print(y)
print(z)


# Named function
def calculate_pay(hourly_rate, hours_worked):
    return hourly_rate * hours_worked


# Inline (lambda) function
calculate_pay_inline = lambda hourly_rate, hours_worked: hourly_rate * hours_worked


# Call the named function
monthly_pay1 = calculate_pay(200, 160)
print("Named function:", monthly_pay1)


# Call the inline function
monthly_pay2 = calculate_pay_inline(200, 160)
print("Inline function:", monthly_pay2)
