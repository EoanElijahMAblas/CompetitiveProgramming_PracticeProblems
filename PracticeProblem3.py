size = int(input("Enter List Size: "))
i = 0
even = 0
odd = 0
while i < size:
    a = int(input("Enter a number: "))
    if a % 2 == 0:
        even += 1
    else:
        odd += 1
    i += 1
print("Even Numbers:", even)
print("Odd Numbers:", odd)
