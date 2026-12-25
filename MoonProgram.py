# Filename: MoonProgram.py
# Date: 12/25/26
# Author: Aoi | shadowsnowwolf
# Description: 
# Gets the month of the year from the user via input and then displays to them the moon name equivalent from Fire Emblem Three Houses
# Assists in gamified schedule planning via the Skill Level System 

# List of moons correlating to each month
moons = {"January" : "Guardian Moon",
         "February" : "Pegasus Moon",
         "March" : "Lone Moon",
         "April" : "Great Tree Moon",
         "May" : "Harpstring Moon",
         "June" : "Garland Moon",
         "July" : "Blue Sea Moon",
         "August" : "Verdant Rain Moon",
         "September" : "Horsebow Moon",
         "October" : "Wyvern Moon",
         "November" : "Red Wolf Moon",
         "December" : "Ethereal Moon"}

is_valid_month = False
# List of keys created through type casting the keys into a list 
moon_keys = list(moons.keys())

# Displays the list of moons to the user:
def display_list_of_moons():
    print("List of months in a year: ")
    print("-----------------------------------------")
    for moon in moons:
        print(f"{moon}")
    print("-----------------------------------------")


# Note: Wrap it in a while loop
def get_moon():
    print()
    while True:
        # Get the month from the user 
        try:
            month_input = input("\nPlease enter a month: ").capitalize()
            # validate the user's input to ensure they gave a valid month
            if month_input in moons:
                is_valid_month = True
                # If they user input entered a valid month, give them the moon for the month they entered:
                # January Moon
                if month_input == moon_keys[0]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[0]}\nMoon: {moons["January"]}")
                    print("----------------------------------------------------------------\n")
                # February Moon
                elif month_input == moon_keys[1]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[1]}\nMoon: {moons["February"]}")
                    print("----------------------------------------------------------------\n")
                # March Moon
                elif month_input == moon_keys[2]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[2]}\nMoon: {moons["March"]}")
                    print("----------------------------------------------------------------\n")
                # April Moon
                elif month_input == moon_keys[3]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[3]}\nMoon: {moons["April"]}")
                    print("----------------------------------------------------------------\n")
                # May Moon
                elif month_input == moon_keys[4]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[4]}\nMoon: {moons["May"]}")
                    print("----------------------------------------------------------------\n")
                # June Moon
                elif month_input == moon_keys[5]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[5]}\nMoon: {moons["June"]}")
                    print("----------------------------------------------------------------\n")
                # July Moon
                elif month_input == moon_keys[6]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[6]}\nMoon: {moons["July"]}")
                    print("----------------------------------------------------------------\n")
                # August Moon
                elif month_input == moon_keys[7]:
                    print("\n\n----------------------------------------------------------------\n")
                    print(f"Month: {moon_keys[7]}\nMoon: {moons["August"]}")
                    print("----------------------------------------------------------------\n")
                # September Moon
                elif month_input == moon_keys[8]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[8]}\nMoon: {moons["September"]}")
                    print("----------------------------------------------------------------\n")
                # October Moon
                elif month_input == moon_keys[9]:
                    print("\n\n----------------------------------------------------------------\n")
                    print(f"Month: {moon_keys[9]}\nMoon: {moons["October"]}")
                    print("----------------------------------------------------------------\n")
                # November Moon
                elif month_input == moon_keys[10]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[10]}\nMoon: {moons["November"]}")
                    print("----------------------------------------------------------------\n")
                # December Moon
                elif month_input == moon_keys[11]:
                    print("\n\n----------------------------------------------------------------")
                    print(f"Month: {moon_keys[11]}\nMoon: {moons["December"]}")
                    print("----------------------------------------------------------------\n")
            else:
                is_valid_month = False
                print("Please enter a valid month.")
        # If they entered an invalid input or month, then give them an error message
        except ValueError:
            print("Error- You did not enter a valid input.")
        # Ask the user if they want to try the program again
        print()
        loop_choice = input("Would you like to try again? (Enter y for yes, anything else to exit the program): ").lower()
        # If the user doesn't choose y, then break the loop and exit the program
        if loop_choice != "y":
            print("Exiting the program...")
            break
        # If the user chooses y, then continue the loop
        else:
            pass


def debug():
    #print(moons["May"])
    print(moon_keys[0])
    print(len(moon_keys))
    #print(moon_keys.index())

#debug()
display_list_of_moons()
get_moon()
