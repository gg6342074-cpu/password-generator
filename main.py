import secrets
import string

my_list = list()

random_numbers = [(secrets.randbelow(10)) for i in range(5)]
random_letters = [(secrets.choice(string.ascii_letters)) for k in range(5)]
signs = "!@#$%^&*"
random_signs = [(secrets.choice(signs)) for v in range(2)]

my_list.append(random_numbers)
my_list.append(random_letters)
my_list.append(random_signs)

flat = [item for sublist in my_list for item in sublist]

print("Your password:")
print(*flat, sep = "")






