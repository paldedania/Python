sentence = input("Enter: ")
result = ""
word = ""

for i in range(len(sentence)):
    if sentence[i] != " ":
        word = sentence[i] + word
    else:
        result += word + " "
        word = ""

result += word
print(result)
