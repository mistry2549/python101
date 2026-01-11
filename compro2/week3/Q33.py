num=input("Entaer number separated by space: ")
s= list(map(int, (num.split(" "))))


s1=s.copy()
s1.reverse()

s2=s.copy()
s2.sort()

s11=list(map(str, s1))
s22=list(map(str, s2))

print(f"Data in original order: {s}")
print(f"Data in reverse order: {s11}")
print(f"Data in descending order: {s22}")

