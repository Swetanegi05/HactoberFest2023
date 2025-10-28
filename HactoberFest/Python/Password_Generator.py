import string
import random

#new code : function to check password strength

def password_strength(pwd):
	length = len(pwd)
	has_digit = any(c.isdigit() for c in pwd)
	has_upper = any(c.isupper() for c in pwd)
	has_lower = any(c.islower() for c in pwd)
	has_special = any(c in string.punctuation for c in pwd)
	if length >=12 and has_digit and has_upper and has_lower and has_special:
		return "Strong"
	elif length >= 8 and(has_digit or has_special):
		return "Medium"
	else:
		return "Weak"

# Getting password length
length = int(input("Enter password length: "))

print('''Choose character set for password from these : 
		1. Digits
		2. Letters
		3. Special characters
		4. Exit''')

characterList = ""

# Getting character set for password
while(True):
	choice = int(input("Pick a number "))
	if(choice == 1):
		
		# Adding letters to possible characters
		characterList += string.ascii_letters
	elif(choice == 2):
		
		# Adding digits to possible characters
		characterList += string.digits
	elif(choice == 3):
		
		# Adding special characters to possible
		# characters
		characterList += string.punctuation
	elif(choice == 4):
		break
	else:
		print("Please pick a valid option!")

password = []

for i in range(length):

	# Picking a random character from our 
	# character list
	randomchar = random.choice(characterList)
	
	# appending a random character to password
	password.append(randomchar)

# printing password as a string
print("The random password is " + "".join(password))

pwd = "".join(password)
print("The random password is "+ pwd)
print("Password strength:",
password_strength(pwd))

#save to file

with open ("generated_password.txt","w")
as file:
	file.write(pwd)
print("Password saved to 
generated_password.txt")
