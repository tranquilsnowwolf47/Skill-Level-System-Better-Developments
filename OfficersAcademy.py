# Filename: OfficersAcademy.py
# Date: 12/25/26
# Author: Aoi | shadowsnowwolf
# Description:


main_menu_choices = ("View Skill Manual","Skill Grade Calculator","Advanced Drill Calculator",
                     "Skill Category List","EXP Accmulation Calculator","View Moons List")

while True:
    print("\nSothis: \"Hmph! It seems you've invaded upon my abode once again mortal! How rude!\"")

    print("\nOfficer's Academy Menu:")
    print("------------------------------------------------------------------------")
    for element, choice in enumerate(main_menu_choices, start=1):
        print(f"{element}. {choice}")

    menu_choice = int(input(f"\nSothis: \"Enter a choice (1-{len(main_menu_choices)})\": "))


    # View the Skill Manual (List of Skills per Skill Category) 
    # 
    # -------------------------------------------------------------------------------
    if menu_choice == 1:
        print()
        import SkillManual

    # Skill Grade Calculator (Levels up Skill Category Letter Grades)
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 2:
        print()
        import SkillGradeProgram

    # Advanced Drill Calculator 
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 3:
        print()

    # Skill Category List 
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 4:
        print()

    # EXP Accmulation Calculator
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 5:
        print()

    # View list of Moons
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 6:
        print()

    # View Moons List
    # 
    #-------------------------------------------------------------------------------
    elif menu_choice == 7:
        print()
        import MoonProgram
        

    print()
    reprompt = input("Sothis: \"Care to try again? (Enter y for yes or anything else to quit)\": ").lower()
    if reprompt != "y":
        print("Sothis: Hmph... leaving already? Don't be a stranger for long, you.")
        break
