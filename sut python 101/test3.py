#bunary to hexadeciamal 

import string

# Get all uppercase letters
letters = string.ascii_uppercase

# Reverse the order of letters
reversed_letters = letters[::-1]

# Add '---' between each letter
spaced_letters = '---'.join(reversed_letters)

# Initialize variables
line_length = 7 * 4 - 1  # (7 letters * 4 chars per letter - 1 for last split)

i = 0

# While loop to print 7 characters per line
while i < len(spaced_letters):
    print(spaced_letters[i:i + line_length])
    i += line_length
