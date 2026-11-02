s = input("Enter: ")

def palindromes(s):
    for i in range(len(s)):
        if s[i]==s[len(s)-1-i]: pass
        else: return False
    else: return True

if  palindromes(s) : print("yes")
else: print("no")