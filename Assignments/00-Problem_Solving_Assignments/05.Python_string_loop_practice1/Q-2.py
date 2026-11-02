string = input("Enter: ")
ans = ""
char = ""
dig = None
for i in range(0,len(string),2):
    char = string[i]
    dig = int(string[i+1])
    ans += char*dig
print(ans)