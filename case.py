
hr = 6
holiday = True

match (hr, holiday):
    case (hr, True) if hr > 0:
        print("Working from home")
    case (hr, False) if hr > 0:
        print("Working in office")
    case (0, True):
        print("Enjoy your holiday!")
    case (0, False):
        print("No work today, but not a holiday!")
    case _:
        print("Invalid input")





# #Write a Python program using a match-case statement to check whether a given day is a weekday or weekend.
# day = input("Enter a day: ").lower()
# match day:
#     case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
#         print(f"{day.capitalize()} is a weekday.")
#     case "saturday" | "sunday":
#         print(f"{day.capitalize()} is a weekend.")
#     case _:
#         print("Invalid day entered.")
#print("name -> Nishkarsh URN -> 2581286") 