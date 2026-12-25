# Filename: OfficersAcademy.py
# Date: 12/25/26
# Author: Aoi | shadowsnowwolf
# Description:


#import Skills
#import MoonProgram
#from Skills.AuthoritySkills import display_s_skills
#display_s_skills()


main_menu_choices = ("View Skill Manual","","Skill Category Leveling Calculator","Advanced Drill Calculator","View Moons List",
                     "Skill Category List","EXP Accmulation Calculator","","","","", )

while True:
    print("Sothis: \"Hmph! It seems you've invaded upon my abode once again mortal!" \
    "How rude!")

    print("Officer's Academy Menu:")
    ("------------------------------------------------------------------------")
    for element, choice in enumerate(main_menu_choices, start=1):
        print(f"{element}. {choice}")

    menu_choice = int(input(f"\nSothis: \"Enter a choice (1-{len(main_menu_choices)})\": "))


    # View list of Moons
    # 
    #-------------------------------------------------------------------------------
    if menu_choice == 1:
        print()

    #
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 2:
        print()

    #
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 3:
        print()

    #
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 4:
        print()

    #
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 5:
        print()

    #
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 6:
        print()

    #
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 7:
        print()

    print()
    reprompt = input("Sothis: \"Care to try again? (Enter y for yes or anything else to quit)\": ").lower()
    if reprompt != "y":
        print("Sothis: Hmph... leaving already? Don't be a stranger for long, you.")
        break
