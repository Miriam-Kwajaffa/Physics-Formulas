

# = formula 1 =input ('Enter a')
# b = formula 2 =input ('Enter b')
# c = formula 3 =input ('Enter c')
# d = formular 4 =input ('Enter d')
# e = formula 5 =input ('Enter e') a

a = ('velocity = displacement/time')
b = ('speed = distance/time')
c = ('area_of_square = lenght^2')
d = ('force = mass*acceleration')
e = ('work done = force*time')


user_input = input("Select a formula: a-e")
if user_input == "a":
    print(a)
elif user_input == "b":
    print(b)
elif user_input == "c":
    print(c)
elif user_input == "d":
    print(d)
elif user_input == "e":
    print(e)
else:
    print("Invalid input")



# if a = formula 1:
#     print('velocity = d/t')
# if b = formula 2:
#     print('force = m*a')
# if c = formula 3:
#     print('area of square = l^2')
# if d = formula 4:
#     print('')
