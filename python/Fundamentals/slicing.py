# pet = "leo"
# print(pet) 
# print(pet[2])

#         012345678901234 
parrot = "Norwegian Blue"

# print(parrot[0:9])        # Norwegian
# print(parrot[10:14])      # Blue
# print(parrot[10:])        # Blue  -- Go till 0
# print(parrot[:9])         # Norwegian -- Start from 0
# print(parrot[:])          # Norwegian Blue 

# If first number is not there then it will start from 0 and if second number is not there then it will go till end of string.

# print(parrot[-4:-2])      # Bl
# print(parrot[-4:12])        # Bl

# print(parrot[0:6:2])        # Nre
# print(parrot[0:6:3])        # Nw

# number = "9,223,372,036,854,775,807"
# print(number[1::4])        # ,,,,,,



# backwards slicing

# letters = "abcdefghijklmnopqrstuvwxyz"
# backwards = letters[::-1]  # zyxwvutsrqponmlkjihgfedcba

# print(backwards)  # zyxwvutsrqponmlkjihgfedcba

days = "Mon, Tue, Wed, Thu, Fri, Sat, Sun"
print(days[::5])

flower = "Pink Lotus"
print('Pink' in flower)