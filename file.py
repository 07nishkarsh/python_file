# # • Create a dictionary and apply the following Methods:
# #  i) Print the dictionary items 
# # ii) access items 
# # iii) use get() iv)change values 
# # v) use len()



# dic = {
#     "name": "Nishkarsh",
#     "age": 19,
#     "city": "Delhi"
# }
# print("name -> Nishkarsh URN -> 2581286")

# #  i) Print the dictionary items
# print("Dictionary items:")
# print(dic.items())
# print("name -> Nishkarsh URN -> 2581286")

# #  ii) Access items
# print("\nAccessing items:")
# print("Name:", dic["name"])
# print("Age:", dic["age"])
# print("City:", dic["city"])
# print("name -> Nishkarsh URN -> 2581286")




# #  iii) Use get()
# print("\nUsing get():")
# print("Name:", dic.get("name"))
# print("Age:", dic.get("age"))
# print("City:", dic.get("city"))
# print("Country:", dic.get("country", "Not Found"))
# print("name -> Nishkarsh URN -> 2581286")




# #  iv) Change values
# print("\nChanging values:")
# dic["age"] = 31
# dic["city"] = "Boston"
# print("Updated dictionary:")
# print (dic)
# print("name -> Nishkarsh URN -> 2581286")





# #  v) Use len()
# print("\nLength of dictionary:", len(dic))
# print("name -> Nishkarsh URN -> 2581286")






# # Q1.Write a Python program to: Take a string as input Print the length of the string
# name = input("Enter a name: ")
# print("Length of the string:", len(name))
# print("name -> Nishkarsh URN -> 2581286")




# # Q2. Write a Python program to: Reverse a given string without using built-in reverse functions
# reversed_name = name[::-1]
# print("Reversed string:", reversed_name)
# print("name -> Nishkarsh URN -> 2581286")





# # Write a Python program to: Convert all lowercase characters in a string to uppercase
# uppercase_name = name.upper()
# print("Uppercase string:", uppercase_name)
# print("name -> Nishkarsh URN -> 2581286")





# Q3. Write a Python program to: Count the number of vowels in a given string
name = input("Enter a name: ")
print(name.count('a') + name.count('e') + name.count('i') + name.count('o') + name.count('u'))
print("name -> Nishkarsh URN -> 2581286")



# #Write a Python program to: Create a list of numbers Display the sum of all elements in the list
# numbers = [1, 2, 3, 4, 5,5,5,5,7,4,2]
# print("Sum of all elements:", sum(numbers))
#print("name -> Nishkarsh URN -> 2581286")



# #Write a Python program to: Find the largest and smallest elements in a list
# print("Largest element:", max(numbers))
# print("Smallest element:", min(numbers))
#print("name -> Nishkarsh URN -> 2581286")


# #Write a Python program to: Count the number of even and odd elements in a list
# even_count = 0
# odd_count = 0
#print("name -> Nishkarsh URN -> 2581286")

# #Write a Python program to: Reverse a list without using the reverse() method
# print("Reversed list:", numbers[::-1])
#print("name -> Nishkarsh URN -> 2581286")


# #Write a Python program to: Remove all duplicate elements from a list
# uni= list(set(numbers))
# print("List after removing duplicates:", uni)
#print("name -> Nishkarsh URN -> 2581286")


# #Write a Python program to: Merge two lists into a single list
# l2 = [8, 9, 10]
# l3 = numbers + l2
# print(l3)
#print("name -> Nishkarsh URN -> 2581286")





# #Write a Python program using a nested if statement to find the largest among three numbers entered by the user.
# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# c = float(input("Enter third number: "))

# if a >= b:
#     if a >= c:
#         largest = a
#     else:
#         largest = c
# else:
#     if b >= c:
#         largest = b
#     else:
#         largest = c
# print("The largest number is:", largest)
#print("name -> Nishkarsh URN -> 2581286")





#Write a Python program using an elif statement to display the grade of a student based on marks obtained.
# marks = float(input("Enter marks obtained: "))

# if (marks >= 90):
#     print("Grade: A")
# elif(marks >= 80):
#     print("Grade: B")
# elif(marks >= 70):
#     print("Grade: C")
# elif(marks >= 60):      
#     print("Grade: D")
# else:
#     print("Grade: F")
# print("name -> Nishkarsh URN -> 2581286")




#Write a Python program using an if–else statement to check whether a given number is positive, negative, or zero.
# no = int(input("Enter a number: "))
# if no >0:
#     print("positive")
# elif(no<0):
#     print("negative")
# else:
#     print("zero")
# print("name -> Nishkarsh URN -> 2581286")




# Take a list of integers and a number as input. Use an if statement to check whether the number is present in the list
# Do not use == for comparison
# numbers = [1, 2, 3, 4, 5]
# num = int(input("Enter a number to check: "))
# if num in numbers:
#     print(num, "is present in the list.")
# else:
#     print(num, "is not present in the list.")
# print("name -> Nishkarsh URN -> 2581286")




# Take a number as input Use a single conditional statement to check whether the number lies between 10 and 20 (inclusive).
#  Print "Valid" or "Invalid"
# number = int(input("Enter a number: "))
# if 10 <= number <= 20:
#     print("Valid")
# else:
#     print("Invalid")
# print("name -> Nishkarsh URN -> 2581286")





# Take a variable data. Use an if statement to check whether data is not empty. Print "Has data" or "Empty"
# data = input("Enter some data: ")
# if data:
#     print("Has data")
# else:
#     print("Empty")
# print("name -> Nishkarsh URN -> 2581286")





#check: The number is divisible by 4 or The number is divisible by 6 but not by 12
# number = int(input("Enter a number: "))
# if (number % 4 == 0) or (number % 6 == 0 and number % 12 != 0):
#     print("Accepted")
# else:
#     print("Not Accepted")
# print("name -> Nishkarsh URN -> 2581286")





# Take three Boolean variables a, b, and c
# Use a single if condition to check:
# The condition should be true only if a is True and
# either b or c is True
# a = True
# b = False
# c = True
# if a and (b or c):
#     print("Condition satisfied")
# else:
#     print("Condition not satisfied")
# print("name -> Nishkarsh URN -> 2581286")









#capitalize()	Converts the first character to upper case
# name = "nishkarsh"
# print(name.capitalize())
# #name -> Nishkarsh URN -> 2581286


#casefold()	Converts string into lower case
# name = "NISHKARSH"
# print(name.casefold())
# #name -> Nishkarsh URN -> 2581286


# center()	Returns a centered string
# name = "nishkarsh"
# print(name.center(20, '*'))
# #name -> Nishkarsh URN -> 2581286 



# s = "vishal.jha.ug25@iilm.edu"

# i = (
#     s.count('a')+
# s.count('e')+s.count('i')+s.count('o')+s.count('u')
# )

# print(i)
