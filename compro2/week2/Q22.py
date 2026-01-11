number=input("Moblie number: ")
print(f"Your mobile number is: {number}")

digits = {d for d in number}
print(digits)

all_digits={'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}

missing=all_digits-digits


Total=len(missing)

if Total>=1:
    print(f"Missing digit: {missing}")
    print(f"Total missing number = {Total}")
else:
    print("There is no missing any digits.")

