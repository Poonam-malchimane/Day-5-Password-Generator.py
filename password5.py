import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
           'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("how many letters would you like in ur password?\n"))
nr_numbers = int(input("how many numbers would you like in ur password?\n"))
nr_symbols = int(input("how many symbols would you like in ur password?\n"))

password_list = []

for letter in range(0,nr_letters):
            password_list.append(random.choice(letters))
         
for number in range(0,nr_numbers):
            password_list.append(random.choice(numbers))

for symbol in range(0,nr_symbols):
            password_list.append(random.choice(symbols))
print(password_list)
random.shuffle(password_list)
password = ""
for char in password_list:
    password += char
print(f"Your password is: {password}")

