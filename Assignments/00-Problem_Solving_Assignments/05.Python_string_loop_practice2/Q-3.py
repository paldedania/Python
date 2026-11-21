S = input("Enter: ")
answer = ""
found = False

for i in range(len(S)):
    count = 0
    for j in range(len(S)):
        if S[i] == S[j]:
            count += 1
    if count == 1:
        answer = S[i]
        found = True
        break

if found:
    print(answer)
else:
    print(-1)
