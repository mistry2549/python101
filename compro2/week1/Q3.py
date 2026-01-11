import math
# Input times as floats, e.g. 9.30 for 9:30 AM
Timein = float(input("Time in: "))
Timeout = float(input("Time out: "))

# Convert to hours and minutes
def to_minutes(t):
    hours = int(t)
    minutes = (t - hours) * 100
    return hours * 60 + minutes

in_minutes = to_minutes(Timein)
out_minutes = to_minutes(Timeout)

# Handle overnight parking
if out_minutes < in_minutes:
    out_minutes += 24 * 60

duration = out_minutes - in_minutes
hours = duration // 60
minutes = duration % 60

print(f"\nYou parked for {hours} hour(s) and {minutes} minute(s).")
# Compute fee
fee = 0
if duration <= 30:
    fee = 0
    print(f"You will not charged !!!.")
    
elif duration <= 120:  # up to 2 hours
    fee = 40
    print(f"You will be charged for the first 2 hours(s).")
    
elif duration < 360:  # up to 6 hours
    extra_hours = math.ceil((duration - 120) / 60)
    fee = 40 + extra_hours * 100 
    print(f"You will be charged for the {hours+1} hours(s).")
    
elif duration == 360:
    fee=500
    print(f"You will be charged for the {hours} hours(s).")
    
elif duration >=360 :  # up to 24 hours
    fee = 2000 
    print(f"You will be charged for the maximum rate.")
    
else:  # over 24 hours
    fee = 2000
    print(f"You will be charged for maximum rate.")
    

print(f"You will pay {fee} baht.")



