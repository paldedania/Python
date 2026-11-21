S = input("Enter: ")
P = input("Enter: ")
count = 0

for i in range(len(S) - len(P) + 1):
    if S[i:i + len(P)] == P:
        count += 1

print(count)
