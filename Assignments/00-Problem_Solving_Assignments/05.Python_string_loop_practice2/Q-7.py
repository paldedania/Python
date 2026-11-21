S1 = input("Enter: ")
S2 = input("Enter: ")
rotation = False

if len(S1) == len(S2):
    n = len(S1)
    for shift in range(n):
        rotated = ""
        for i in range(n):
            rotated += S1[(i + shift) % n]
        if rotated == S2:
            rotation = True
            break

if rotation:
    print("yes")
else:
    print("no")
