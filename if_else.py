# x =4
# y = 9
# if(x>y):
#     print("false")
# else:
#     print("true")






# x = 18
# if(x>18):
#     print("x is greater than 18")
# elif(x== 18):
#     print("x is = 18")
# else:
#     print("x is less than 18")





#short hand if else statement
# a =3
# b= 4
# print(a, ":a is greater") if a>b else print(b, ":b is greater") if b>a else print("both are equal")



# humi = 45
# is_raining = False
# is_holaday = True

# if(humi<=60 and not is_raining and is_holaday):
#     print("go for a walk")
# else:
#     print("stay home")humi = 45
# is_raining = False
# is_holaday = True

# if(humi<=60 and not is_raining and is_holaday):
#     print("go for a walk")
# else:
#     print("stay home")





# age = 20
# is_student = False
# has_discount = True

# if(age > 18 and not is_student and has_discount):
#     print ("eligible for discount ")
# else:
#     print("not eligible for discount")




salary = 4500
is_government_employee = False
has_loan = False

if ((salary < 300000 or salary > 1000000) and not is_government_employee) or has_loan:
    print("Tax benefit applicable!")
else:
    print("Tax benefit not applicable.")
