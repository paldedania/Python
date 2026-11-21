sentence = input("Enter: ")
word = ""
longest = ""

for i in range(len(sentence)):
    if sentence[i] != " ":
        word += sentence[i]
    else:
        if len(word) > len(longest):
            longest = word
        word = ""

if len(word) > len(longest):
    longest = word

print(longest)
