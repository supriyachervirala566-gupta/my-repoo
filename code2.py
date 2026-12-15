num = 12345
count = 0

if num == 0:
    count = 1
else:
    num = abs(num)
    while num > 0:
        num //= 10  # Removes the last digit
        count += 1

print(count)  # Output: 5
