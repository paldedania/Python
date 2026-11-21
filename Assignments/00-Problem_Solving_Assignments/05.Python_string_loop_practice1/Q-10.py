S = input("Enter: ")
C = input("Enter: ")
result = ""

for i in range(len(S)):
    if S[i] != C:
        result += S[i]

print(result)
