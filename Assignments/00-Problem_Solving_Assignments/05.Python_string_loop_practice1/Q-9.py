S = input("Enter: ")
C = input("Enter: ")
index = -1
i = 0

while i < len(S):
    if S[i] == C:
        index = i
        break
    i += 1

print(index)
