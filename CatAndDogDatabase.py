
import requests
import webbrowser


# DOG INFORMATION
def dog_information():
    print("\n=== Dog Information ===")

    response = requests.get("https://dog.ceo/api/breeds/list/all")
    data = response.json()

    breed = input("Enter a dog breed to search for: ")
    breed = breed.lower().replace(" ", "")

    if breed not in data["message"]:
        print("Breed not found!")
        return

    print(f"\nBreed '{breed}' found!")

    while True:
        print("\nWhat would you like to do?")
        print("1. Display details")
        print("2. Show image")
        print("3. Return to main menu")

        action = input("Choose an option: ")

        if action == "1":
            details_response = requests.get(
                "https://dogapi.dog/api/v2/breeds"
            )
            details_data = details_response.json()

            found_breed = None

            for item in details_data["data"]:
                api_breed = item["attributes"]["name"]
                api_breed = api_breed.lower().replace(" ", "")

                if api_breed == breed:
                    found_breed = item
                    break

            if found_breed is not None:
                attributes = found_breed["attributes"]

                print("\nBreed details:")
                print("Name:", attributes.get("name", "Not available"))
                print("Description:", attributes.get("description", "Not available"))
                print("Life expectancy:", attributes.get("life", "Not available"))
                print("Male weight:", attributes.get("male_weight", "Not available"))
                print("Female weight:", attributes.get("female_weight", "Not available"))

            else:
                print("Detailed information not found for this breed.")

        elif action == "2":
            image_response = requests.get(
                f"https://dog.ceo/api/breed/{breed}/images/random"
            )
            image_data = image_response.json()

            if image_data["status"] == "success":
                webbrowser.open(image_data["message"])
            else:
                print("Could not find an image.")

        elif action == "3":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Try again.")


# CAT INFORMATION
def cat_information():
    print("\n=== Cat Information ===")

    response = requests.get("https://catfact.ninja/breeds")
    data = response.json()
    
    print("Status code:", response.status_code)

    breeds = data["data"]

    breed = input("Enter a cat breed to search for: ").lower()

    found_breed = None

    for item in breeds:
        if item["breed"].lower() == breed:
            found_breed = item
            break

    if found_breed is None:
        print("Breed not found!")
        return

    print(f"\nBreed '{found_breed['breed']}' found!")

    while True:
        print("\nWhat would you like to do?")
        print("1. Display details")
        print("2. Show image")
        print("3. Return to main menu")

        action = input("Choose an option: ")

        if action == "1":
         print("\nCat breed details:")
         print("Breed:", found_breed["breed"])
         print("Country:", found_breed["country"])
         print("Origin:", found_breed["origin"])
         print("Coat:", found_breed["coat"])
         print("Pattern:", found_breed["pattern"])

         breeds = data["data"]
         print(breeds[0])
            

        elif action == "2":
            breed_id = found_breed["id"]

            image_response = requests.get(
                f"https://api.thecatapi.com/v1/images/search?breed_ids={breed_id}"
            )
            image_data = image_response.json()

            if image_data:
                webbrowser.open(image_data[0]["url"])
            else:
                print("Could not find an image.")

        elif action == "3":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Try again.")


# MAIN MENU
while True:
    print("\n=== Cat & Dog Database ===")
    print("1. Dog information")
    print("2. Cat information")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        dog_information()

    elif choice == "2":
        cat_information()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
