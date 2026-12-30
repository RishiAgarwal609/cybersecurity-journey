# age = input("Enter your age: ")
# print("I think you are " +  age + " years old")


# Replacemenmt Field with format method
#age = 16
#print("You are {0} years old".format(age))

#print(" There are {0} days in {1},  {2}, {3}, {4}, {5}, {6}, and {7}".format(31, "Janu", "Mar", "May", "Jul", "Aug", "Oct", "Dec"))


# It uses the number of replacement to replace the value in the string. 
#print("Jan: {2}, Feb: {0}, Mar: {2}, Apr: {1}, May: {2}, Jun: {1}, Jul: {2}, Aug: {2}, Sep: {1}, Oct: {2}, Nov: {1}, Dec: {2}".format(28, 30, 31))


# in this type of replacement the values are right aligned.
for i in range(1, 21):
    print("No. {0:2} squared is {1:3} and cubed is {2:4}".format(i, i ** 2, i ** 3))

print()

# in this type of replacement the values are left aligned. greater than sign is used for left alignment.
for i in range(1, 21):
    print("No. {0:<2} squared is {1:<3} and cubed is {2:<4}".format(i, i ** 2, i ** 3))

print()

# in this type of replacement the values are center aligned.upper face sign is used for center alignment.
for i in range(1, 21):
    print("No. {0:^2} squared is {1:^3} and cubed is {2:^4}".format(i, i ** 2, i ** 3))

print()

print("Pi is approximately {0:12}".format(22 / 7))
