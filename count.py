start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
even = 0
odd = 0
for i in range(start, end + 1):
    if i % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even numbers count:", even)
print("Odd numbers count:", odd)
