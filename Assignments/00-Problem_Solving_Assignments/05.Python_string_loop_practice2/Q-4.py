S1 = input("Enter: ")
S2 = input("Enter: ")
anagram = True

if len(S1) != len(S2):
    anagram = False
else:
    for i in range(len(S1)):
        count1 = 0
        count2 = 0
        for j in range(len(S1)):
            if S1[i] == S1[j]:
                count1 += 1
        for j in range(len(S2)):
            if S1[i] == S2[j]:
                count2 += 1
        if count1 != count2:
            anagram = False
            break

if anagram:
    print("yes")
else:
    print("no")
