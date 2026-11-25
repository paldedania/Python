ans = 0
def fac(n):
    global ans
    if n <1:
        print(ans)
        return
    ans+=1
    n=n//10
    fac(n) 
fac(int(input("Enter your number: ")))