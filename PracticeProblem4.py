size = int(input("Enter Range: "))
i = 0
a = 0
while i < size:
    a = i + 1
    if a % 2 == 0 and a % 7 == 0:
        print(a)
    i += 1
