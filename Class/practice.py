string=  input("What is your input: ")
string+= " "
first= None
second=None
count=1
ans=""

for i in range(len(string)):
    first = string[i]
    if not(i+1>len(string)-1):
        second = string[i+1]
    else:
        second = string[i]
    if first==second:
        count+=1
    else:
        first=string[i+1]
        ans+= f"{string[i]}{count}"
        count=1
print(ans)

