start = 97
end = 122

print(f"{'Dec':<4} {'Hex':<4} {'Oct':<4} {'Chr':<4}")

for i in range(start, end + 1):
    decimal_value = i
    hex_value = hex(i)
    hex_value = hex_value[2:]
    octal_value = oct(i)
    octal_value = octal_value[2:]
    char_value = chr(i)
    print(f"{decimal_value:>3} {hex_value:>4} {octal_value:>4} {char_value:>4}")
