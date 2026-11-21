S = input("Enter: ")
P = input("Enter: ")
i = 0
j = 0

while i < len(S) and j < len(P):
    if S[i] == P[j]:
        j += 1
    i += 1

if j == len(P):
    print("yes")
else:
    print("no")
