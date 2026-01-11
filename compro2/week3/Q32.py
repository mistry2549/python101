word=str(input("Please enter a string: "))

char_count = {}

for ch in word:
    if ch.isalpha():
        ch_lower = ch.lower()  
        if ch_lower in char_count:
            char_count[ch_lower] += 1
        else:
            char_count[ch_lower] = 1

print("Date in dictinary: ", char_count)