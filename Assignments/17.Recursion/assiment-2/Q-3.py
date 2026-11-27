string = input("Enter your string: ")
index = len(string)-1
i = 0
def palindrome(i,index):
    if string[i]!=string[index]:
        return False
    if i>index:
        return True
    palindrome(i+1,index-1)

if palindrome(i,index) == None:
    print("yes")
else:
    print("no")