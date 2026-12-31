#MainOperators:
# +
print(1 + 2) # --> 3 (int + int == int)
print(2 + 3.0) # --> 5.0 (int + float == float)
# print("2" + 5) # --> ERROR (str + int == ERROR)
print("2" + "5") # --> "25" (str + str == str)

# -
print(1 - 2) # --> -1 (int - int == int)
print(1 - 2.4) # --> -1.4 (int - float == float)
print("2" - 5) # --> ERROR (str - int == ERROR)
print("2" - "5") # --> ERROR (str - str == ERROR)

# /
print(10 / 2) # --> 5.0 (int / int == float)
print(10 / 0.5) # --> 20.0 (int / float == float)
print("2" / 5) # --> ERROR (str / int == ERROR)
print("2" / "5") # --> ERROR (str / str == ERROR)

# *
print(10 * 2) # --> 20 (int * int == int)
print(10 * 0.5) # --> 5.0 (int * float == float)
print("2" * 5) # --> 22222 (str * int == str)
print("2" * "5") # --> ERROR (str * str == ERROR)
print("2" * 2.5) # --> ERROR (str * float == ERROR)

#Others:
print(5 // 3) # --> 1 (int)
print(5 % 3) # --> 2 (int)
print(2 ** 3) # --> 8 (int)
