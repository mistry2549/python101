
s = 'ANIMALS'


ch = input("Enter a letter to search: ")


indexes = [i for i, c in enumerate(s) if c == ch]

if indexes:
    print(f"Found '{ch}' at index:", ", ".join(map(str, indexes)))
else:
    print(f"cannot find '{ch}'")
