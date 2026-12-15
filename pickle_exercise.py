
import pickle
import os


filename = "stocks.pickle"

if os.path.exists(filename) and os.path.getsize(filename) > 0:
    with open(filename, "rb") as file:
        stock_data = pickle.load(file)
    print("Existing stock data:")
    print(stock_data)
else:
    stock_data = {}
    print("No saved data found. Starting with an empty dictionary.")

# Request new data from the user
while True:
    key = input("\nEnter stock code (or 'stop' to finish): ")

    if key.lower() == "stop":
        break

    value = input("Enter stock description: ")

    stock_data[key] = value

# Save updated dictionary to pickle
with open(filename, "wb") as file:
    pickle.dump(stock_data, file)

print("\nUpdated stock dictionary:")
print(stock_data)

print("\nData saved successfully!")
