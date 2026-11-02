string = input("Enter: ")
count = 0

for i in range(len(string)):
    if string[i] in "aeiou" :
        count+=1
print(count)

