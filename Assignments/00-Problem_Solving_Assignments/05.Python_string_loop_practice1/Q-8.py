string = input("Enter: ")
count = 0

for i in range(len(string)):
    if string[i] in "1234567890" :
        count+=1
print(count)

