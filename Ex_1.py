#Write a program to check a person is eligible for voting or not (accept
# age from user)
a = int(input('nhap tuoi:'))

if a >= 18:
        print ('du dieu kien bo phieu:')
else:
        print('chua du dieu kien bo phieu')


# Write a program to check whether a number entered by user is even or
# odd.

b = int(input('enter your number:'))

if b  == 0:
    print('0')

elif b % 2 ==0:
    print('so chan')

else :
    print('so le')

# . Write a program to check whether a number is divisible by 7 or not
c = int(input('nhap so:'))

if c % 7==0:
    print('chia het cho 7')
else:
    print('khong chia het cho 7')

# Write a program to check the last digit od a number (entered by user)
# is divisible by 3 or not.

d = int(input('nhap so:'))

last_digit = d % 10 3 #LAY CHU SO CUOI

if last_digit % 3==0:
    print('chi het cho 3')

else:
    print('khong chia het cho 3')


# 5. Write a Python program to guess a number between 1 and 9.
#                 import random
#                 x=random.randint(1,9)

import random

# Generate a random number between 1 and 9
x = random.randint(1, 9)

# Ask the user to guess
guess = int(input("Guess a number between 1 and 9: "))

# Check if the guess is correct
if guess == x:
    print("Congratulations! You guessed it right 🎉")
else:
    print(f"Oops! The correct number was {x}. Better luck next time!")




# Write a program to accept a number from 1 to 7 and display the name
# of the day like 1 for Sunday, 2 for Monday and so on.

# Accept a number from the user
num = int(input("Enter a number (1-7): "))

# Using if-elif-else statements
if num == 1:
    print("Sunday")
elif num == 2:
    print("Monday")
elif num == 3:
    print("Tuesday")
elif num == 4:
    print("Wednesday")
elif num == 5:
    print("Thursday")
elif num == 6:
    print("Friday")
elif num == 7:
    print("Saturday")
else:
    print("Invalid input! Please enter a number between 1 and 7.")
