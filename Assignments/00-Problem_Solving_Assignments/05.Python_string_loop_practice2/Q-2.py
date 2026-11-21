S = input("Enter: ")
result = ""
count = 1

for i in range(1, len(S)):
    if S[i] == S[i - 1]:
        count += 1
    else:
        result += S[i - 1] + str(count)
        count = 1

result += S[len(S) - 1] + str(count)
print(result)
