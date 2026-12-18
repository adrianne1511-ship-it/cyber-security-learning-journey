
class PoliceOfficer:

    def __init__(self, name, surname, age, crimes_stopped):
        self.name = name
        self.surname = surname
        self.age = age
        self.crimes_stopped = crimes_stopped
        self.commendations = []

    # Add a commendation to the list
    def add_commendation(self, commendation):
        self.commendations.append(commendation)

    # Display all officer details
    def display_details(self):
        print("\n--- Police Officer Details ---")
        print("Name:", self.name)
        print("Surname:", self.surname)
        print("Age:", self.age)
        print("Crimes stopped:", self.crimes_stopped)
        print("Commendations:")

        for commendation in self.commendations:
            print("-", commendation)


# Main program

# Create a Police Officer object
officer1 = PoliceOfficer("John", "Smith", 32, 15)

# Add commendations
officer1.add_commendation("Awarded for saving a civilian.")
officer1.add_commendation("Awarded for exceptional bravery.")
officer1.add_commendation("Recognised for outstanding service.")

# Display all details
officer1.display_details()

