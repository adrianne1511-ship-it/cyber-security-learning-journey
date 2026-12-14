
import mymodules

# Create a time object
time1 = mymodules.create_time()

# Display local time
mymodules.output_local_time(time1)

# Create another time object
time2 = mymodules.create_time()

# Calculate difference
print(mymodules.calculate_difference(time2, time1))

# Generate random number
print(mymodules.generate_random(100))
