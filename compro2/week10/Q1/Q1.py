
with open("number.txt", "w") as f:
    for i in range(1000):
        f.write(f"{i:03d} ")
        if (i + 1) % 10 == 0:
            f.write("\n")

print("Sucess")