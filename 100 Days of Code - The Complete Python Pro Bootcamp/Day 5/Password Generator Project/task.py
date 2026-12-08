import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

random_password = []
random_letters = []
random_symbols = []
random_numbers = []

for i in range(nr_letters):
    #print(random.choice(letters[i]))
    random_letter = random.choice(letters)
    random_letters.append(random_letter)
    random_password.append(random_letter)
for j in range(nr_symbols):
    #print(random.choice(symbols[j]))
    random_symbol = random.choice(symbols)
    random_symbols.append(random_symbol)
    random_password.append(random_symbol)
for k in range(nr_numbers):
    #print(random.choice(numbers[k]))
    random_number = random.choice(numbers)
    random_numbers.append(random_number)
    random_password.append(random_number)

print(random_password)

print(len(random_password))
print(len(random_letters))
print(len(random_symbols))
print(len(random_numbers))

#Using random.shuffle would be even better

final_password = ""
for l in range(int(len(random_password))):
    #print(random.choice(random_password[l]))
    final_password += random.choice(random_password)
print(f"Your final password is: {final_password}")