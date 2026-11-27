string = input("Enter your string: ")
c = input("Enter a single character: ")
index = 0
count = 0
def here(index):
    global count
    if index>len(string)-1:
        return
    if string[index]==c:
        count +=1

    here(index+1)

here(index)
print(count)