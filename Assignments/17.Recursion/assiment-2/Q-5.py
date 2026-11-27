inp1=int(input("Enter your first number: "))
inp2=int(input("Enter your second number: "))
num = 0
if inp1>inp2:
    num=inp2
else:
    num=inp1
count=1
ans=1
def funct(count):
    global inp1,inp2,num,ans

    if count>num:
        return
    if inp1%count == 0 and inp2%count ==0:
        ans=count

    funct(count+1)
funct(count)
print(ans)