string = input("enter: ")
mid = len(string)//2
s1 = string[:mid]
s2 = string[mid:]
def palindromes(s):
    for i in range(len(s)//2):
        if s[i]==s[len(s)-1-i]: pass
        else: return False
    else: return True

if  palindromes(s1) & palindromes(s2): print("yes")
else: print("no")